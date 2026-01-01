"""
Iambic keyer implementation for software CW keying
"""

import time
import asyncio
import logging
from typing import Callable, Awaitable, Optional

logger = logging.getLogger(__name__)


class IambicKeyer:
    """
    Software iambic keyer logic (Mode A and Mode B).
    
    Generates precise dit/dah elements with proper timing and spacing.
    Supports squeeze keying and iambic memory (Mode B).
    """
    
    # State constants
    IDLE = 0
    DIT = 1
    DAH = 2
    
    def __init__(self, wpm: int = 20, mode: str = 'B'):
        """
        Initialize iambic keyer.
        
        Args:
            wpm: Speed in words per minute (5-60)
            mode: 'A' or 'B' (B has memory)
        """
        self.mode = mode.upper()
        self.set_speed(wpm)
        
        # State
        self.state = self.IDLE
        self.dit_memory = False
        self.dah_memory = False
    
    def set_speed(self, wpm: int):
        """
        Set keyer speed in WPM.
        
        Args:
            wpm: Words per minute (5-60 typical range)
        """
        self.wpm = wpm
        self.dit_duration = 1200 / wpm  # milliseconds
        self.dah_duration = self.dit_duration * 3
        self.element_space = self.dit_duration
        logger.debug(f"Iambic keyer speed set to {wpm} WPM (dit={self.dit_duration:.1f}ms)")
    
    async def update(self, 
                    paddle_reader: Callable[[], tuple[bool, bool]],
                    send_element_callback: Callable[[bool, float], Awaitable[None]],
                    pre_arm_callback: Optional[Callable[[], Awaitable[None]]] = None) -> bool:
        """
        Main keyer update - generates iambic elements.
        
        This method should be called repeatedly in a loop. It reads paddle state,
        maintains iambic state machine, and calls callbacks to output elements.
        
        Args:
            paddle_reader: Synchronous function() -> (dit: bool, dah: bool)
            send_element_callback: Async function(key_down: bool, duration_ms: float)
            pre_arm_callback: Async function() - called ONCE before first element
        
        Returns:
            True if keyer active (generating elements), False if idle
        """
        # Read current paddle states
        dit_paddle, dah_paddle = paddle_reader()
        
        # State: IDLE - waiting for paddle press
        if self.state == self.IDLE:
            if dit_paddle:
                self.dit_memory = False
                self.dah_memory = False
                self.state = self.DIT
                
                # Pre-arm TX before first element (allows settling time)
                if pre_arm_callback:
                    await pre_arm_callback()
                
                # Send dit
                await send_element_callback(True, self.dit_duration)
                time.sleep(self.dit_duration / 1000.0)
                await send_element_callback(False, self.element_space)
                time.sleep(self.element_space / 1000.0)
                
                # Check for opposite paddle (Mode B memory)
                dit_paddle, dah_paddle = paddle_reader()
                if self.mode == 'B' and dah_paddle:
                    self.dah_memory = True
                    
            elif dah_paddle:
                self.dit_memory = False
                self.dah_memory = False
                self.state = self.DAH
                
                # Pre-arm TX before first element (allows settling time)
                if pre_arm_callback:
                    await pre_arm_callback()
                
                # Send dah
                await send_element_callback(True, self.dah_duration)
                time.sleep(self.dah_duration / 1000.0)
                await send_element_callback(False, self.element_space)
                time.sleep(self.element_space / 1000.0)
                
                # Check for opposite paddle (Mode B memory)
                dit_paddle, dah_paddle = paddle_reader()
                if self.mode == 'B' and dit_paddle:
                    self.dit_memory = True
            else:
                return False  # Still idle
        
        # State: DIT - just sent a dit, decide next element
        elif self.state == self.DIT:
            # Sample paddles during element space
            dit_paddle, dah_paddle = paddle_reader()
            if dit_paddle:
                self.dit_memory = True
            if dah_paddle:
                self.dah_memory = True
            
            # Decide next element - DAH has priority (opposite paddle)
            if self.dah_memory:
                self.dah_memory = False
                self.state = self.DAH
                
                await send_element_callback(True, self.dah_duration)
                time.sleep(self.dah_duration / 1000.0)
                await send_element_callback(False, self.element_space)
                time.sleep(self.element_space / 1000.0)
                
                # Mode B: Check for opposite paddle during element
                dit_paddle, dah_paddle = paddle_reader()
                if self.mode == 'B' and dit_paddle:
                    self.dit_memory = True
                    
            elif self.dit_memory:
                self.dit_memory = False
                self.state = self.DIT
                
                await send_element_callback(True, self.dit_duration)
                time.sleep(self.dit_duration / 1000.0)
                await send_element_callback(False, self.element_space)
                time.sleep(self.element_space / 1000.0)
                
                # Mode B: Check for opposite paddle during element
                dit_paddle, dah_paddle = paddle_reader()
                if self.mode == 'B' and dah_paddle:
                    self.dah_memory = True
            else:
                # No memory, return to idle
                self.state = self.IDLE
                return False
        
        # State: DAH - just sent a dah, decide next element
        elif self.state == self.DAH:
            # Sample paddles during element space
            dit_paddle, dah_paddle = paddle_reader()
            if dit_paddle:
                self.dit_memory = True
            if dah_paddle:
                self.dah_memory = True
            
            # Decide next element - DIT has priority (opposite paddle)
            if self.dit_memory:
                self.dit_memory = False
                self.state = self.DIT
                
                await send_element_callback(True, self.dit_duration)
                time.sleep(self.dit_duration / 1000.0)
                await send_element_callback(False, self.element_space)
                time.sleep(self.element_space / 1000.0)
                
                # Mode B: Check for opposite paddle during element
                dit_paddle, dah_paddle = paddle_reader()
                if self.mode == 'B' and dah_paddle:
                    self.dah_memory = True
                    
            elif self.dah_memory:
                self.dah_memory = False
                self.state = self.DAH
                
                await send_element_callback(True, self.dah_duration)
                time.sleep(self.dah_duration / 1000.0)
                await send_element_callback(False, self.element_space)
                time.sleep(self.element_space / 1000.0)
                
                # Mode B: Check for opposite paddle during element
                dit_paddle, dah_paddle = paddle_reader()
                if self.mode == 'B' and dit_paddle:
                    self.dit_memory = True
            else:
                # No memory, return to idle
                self.state = self.IDLE
                return False
        
        return True  # Keyer is active
