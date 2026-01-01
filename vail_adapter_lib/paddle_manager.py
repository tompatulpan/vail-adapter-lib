"""
High-level paddle manager with firmware auto-detection
"""

import logging
from typing import Optional, Tuple, Dict, Any
from .keyer_backends import KeyerBackend, VailFirmwareBackend, CustomFirmwareBackend

logger = logging.getLogger(__name__)


class PaddleManager:
    """
    High-level manager for CW paddle input with automatic firmware detection.
    
    Supports both Vail firmware (hardware keyer) and custom firmware (software keyer).
    Auto-detects which firmware is installed by checking for MIDI device.
    """
    
    def __init__(self, config: Dict[str, Any]):
        """
        Initialize paddle manager.
        
        Args:
            config: Configuration dictionary with keys:
                - usb_hid: USB HID device settings (vendor_id, product_id, device_path, keyer_mode)
                - vail_adapter: Vail firmware settings (enabled, keyer_mode, speed_wpm, etc.)
        """
        self.config = config
        self.backend: Optional[KeyerBackend] = None
        self._firmware_type: Optional[str] = None
        
    def initialize(self) -> bool:
        """
        Initialize paddle manager and detect firmware type.
        
        Returns:
            True if initialization successful, False otherwise
        """
        # Check if Vail firmware explicitly enabled/disabled
        vail_enabled = self.config.get('vail_adapter', {}).get('enabled', None)
        
        if vail_enabled is True:
            # Explicitly requested Vail firmware
            logger.info("Vail firmware explicitly enabled in config")
            self.backend = VailFirmwareBackend()
            self._firmware_type = "vail"
        elif vail_enabled is False:
            # Explicitly requested custom firmware
            logger.info("Custom firmware explicitly enabled in config")
            self.backend = CustomFirmwareBackend()
            self._firmware_type = "custom"
        else:
            # Auto-detect by trying Vail firmware first
            logger.info("Auto-detecting firmware type...")
            
            # Try Vail firmware (checks for MIDI device)
            vail_backend = VailFirmwareBackend()
            if vail_backend.initialize(self.config):
                logger.info("Detected Vail firmware (MIDI device found)")
                self.backend = vail_backend
                self._firmware_type = "vail"
            else:
                # Fall back to custom firmware
                logger.info("MIDI device not found, using custom firmware")
                self.backend = CustomFirmwareBackend()
                self._firmware_type = "custom"
        
        # Initialize the selected backend
        if self.backend and self.backend.initialize(self.config):
            logger.info(f"Paddle manager initialized with {self._firmware_type} firmware")
            return True
        else:
            logger.error("Failed to initialize paddle backend")
            return False
    
    def read_paddles(self) -> Tuple[bool, bool]:
        """
        Read current paddle state.
        
        Returns:
            (left_pressed, right_pressed) tuple
        """
        if not self.backend:
            return (False, False)
        return self.backend.read_paddles()
    
    def needs_python_keyer(self) -> bool:
        """
        Check if Python iambic keyer logic is needed.
        
        Returns:
            True if software keyer needed (custom firmware)
            False if hardware keyer in firmware (Vail firmware)
        """
        if not self.backend:
            return False
        return self.backend.needs_python_keyer()
    
    def get_firmware_type(self) -> str:
        """
        Get detected firmware type.
        
        Returns:
            "vail" or "custom"
        """
        return self._firmware_type or "unknown"
    
    def get_backend(self) -> Optional[KeyerBackend]:
        """
        Get the underlying backend instance.
        
        Returns:
            KeyerBackend instance or None
        """
        return self.backend
    
    def close(self):
        """Clean up resources."""
        if self.backend:
            self.backend.close()
            self.backend = None
