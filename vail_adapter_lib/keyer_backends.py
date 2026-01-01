"""
Backend abstraction for different keyer firmware implementations
"""

from abc import ABC, abstractmethod
from typing import Tuple, Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)


class KeyerBackend(ABC):
    """
    Abstract base class for keyer backend implementations.
    
    Defines the interface that all backend implementations must support.
    """
    
    @abstractmethod
    def initialize(self, config: Dict[str, Any]) -> bool:
        """
        Initialize the backend with configuration.
        
        Args:
            config: Configuration dictionary
            
        Returns:
            True if initialization successful, False otherwise
        """
        pass
    
    @abstractmethod
    def read_paddles(self) -> Tuple[bool, bool]:
        """
        Read current paddle state.
        
        Returns:
            (left_pressed, right_pressed) tuple
        """
        pass
    
    @abstractmethod
    def needs_python_keyer(self) -> bool:
        """
        Check if Python iambic keyer logic is needed.
        
        Returns:
            True if software keyer needed, False if hardware keyer in firmware
        """
        pass
    
    @abstractmethod
    def close(self):
        """Clean up resources."""
        pass


class VailFirmwareBackend(KeyerBackend):
    """
    Backend for Vail adapter firmware (hardware keyer).
    
    Features:
    - Hardware-precise timing (no jitter)
    - 9 keyer modes
    - MIDI configuration
    - USB HID keyboard output
    """
    
    def __init__(self):
        self.hid_reader = None
        self.midi_config = None
        self._initialized = False
    
    def initialize(self, config: Dict[str, Any]) -> bool:
        """Initialize Vail firmware backend."""
        try:
            # Import dependencies
            from .hid_reader import HIDReader
            try:
                from .midi_config import VailMIDIConfig
                midi_available = True
            except ImportError:
                logger.warning("MIDI library not available, skipping Vail configuration")
                midi_available = False
            
            # Check for MIDI device (indicates Vail firmware)
            if midi_available:
                self.midi_config = VailMIDIConfig()
                midi_device = self.midi_config.find_vail_adapter()
                
                if not midi_device:
                    logger.debug("No MIDI device found, not Vail firmware")
                    return False
                
                logger.info(f"Found Vail MIDI device: {midi_device}")
                
                # Configure adapter if settings provided
                vail_config = config.get('vail_adapter', {})
                if vail_config and self.midi_config.open():
                    try:
                        self.midi_config.configure_adapter(vail_config)
                        logger.info("Vail adapter configured via MIDI")
                    except Exception as e:
                        logger.warning(f"Failed to configure Vail adapter: {e}")
                    finally:
                        self.midi_config.close()
            
            # Initialize HID reader for paddle input
            usb_config = config.get('usb_hid', {})
            vendor_id = usb_config.get('vendor_id', 0x2886)
            product_id = usb_config.get('product_id', 0x802f)
            device_path = usb_config.get('device_path')
            
            # HIDReader expects hex strings, not integers
            vid_str = f"{vendor_id:04x}" if isinstance(vendor_id, int) else vendor_id
            pid_str = f"{product_id:04x}" if isinstance(product_id, int) else product_id
            
            self.hid_reader = HIDReader(device_path=device_path, vid=vid_str, pid=pid_str)
            
            if not self.hid_reader.connect():
                logger.error("Failed to connect to USB HID device")
                return False
            
            self._initialized = True
            logger.info("Vail firmware backend initialized")
            return True
            
        except Exception as e:
            logger.error(f"Failed to initialize Vail firmware backend: {e}")
            return False
    
    def read_paddles(self) -> Tuple[bool, bool]:
        """Read paddle state from Vail firmware (pre-timed elements)."""
        if not self._initialized or not self.hid_reader:
            return (False, False)
        
        try:
            data = self.hid_reader.read(timeout_ms=1)
            if data and len(data) >= 8:
                # Vail firmware outputs keyboard events
                # Left Ctrl (0xE0) = dit, Right Ctrl (0xE4) = dah
                left_ctrl = 0xE0 in data
                right_ctrl = 0xE4 in data
                return (left_ctrl, right_ctrl)
        except Exception as e:
            logger.debug(f"HID read error: {e}")
        
        return (False, False)
    
    def needs_python_keyer(self) -> bool:
        """Vail firmware has hardware keyer, no Python logic needed."""
        return False
    
    def close(self):
        """Clean up resources."""
        if self.hid_reader:
            self.hid_reader.close()
            self.hid_reader = None
        if self.midi_config:
            self.midi_config.close()
            self.midi_config = None
        self._initialized = False


class CustomFirmwareBackend(KeyerBackend):
    """
    Backend for custom firmware (software keyer).
    
    Features:
    - Simple HID output (button states)
    - Python handles iambic keyer logic
    - Lower latency
    - More timing control
    """
    
    def __init__(self):
        self.hid_reader = None
        self._initialized = False
    
    def initialize(self, config: Dict[str, Any]) -> bool:
        """Initialize custom firmware backend."""
        try:
            from .hid_reader import HIDReader
            
            usb_config = config.get('usb_hid', {})
            vendor_id = usb_config.get('vendor_id', 0x2886)
            product_id = usb_config.get('product_id', 0x802f)
            device_path = usb_config.get('device_path')
            
            self.hid_reader = HIDReader(vendor_id, product_id, device_path)
            # HIDReader expects hex strings, not integers
            vid_str = f"{vendor_id:04x}" if isinstance(vendor_id, int) else vendor_id
            pid_str = f"{product_id:04x}" if isinstance(product_id, int) else product_id
            
            self.hid_reader = HIDReader(device_path=device_path, vid=vid_str, pid=pid_str)
            return True
            
        except Exception as e:
            logger.error(f"Failed to initialize custom firmware backend: {e}")
            return False
    
    def read_paddles(self) -> Tuple[bool, bool]:
        """Read paddle state from custom firmware (raw button states)."""
        if not self._initialized or not self.hid_reader:
            return (False, False)
        
        try:
            data = self.hid_reader.read(timeout_ms=1)
            if data and len(data) >= 8:
                # Custom firmware outputs keyboard events
                # Left Ctrl (0xE0) = dit, Right Ctrl (0xE4) = dah
                left_ctrl = 0xE0 in data
                right_ctrl = 0xE4 in data
                return (left_ctrl, right_ctrl)
        except Exception as e:
            logger.debug(f"HID read error: {e}")
        
        return (False, False)
    
    def needs_python_keyer(self) -> bool:
        """Custom firmware needs Python iambic keyer logic."""
        return True
    
    def close(self):
        """Clean up resources."""
        if self.hid_reader:
            self.hid_reader.close()
            self.hid_reader = None
        self._initialized = False
