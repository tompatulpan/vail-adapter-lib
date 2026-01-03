"""
Vail Adapter Library

Python library for interfacing with XIAO SAMD21 CW paddle adapters,
supporting both Vail firmware (hardware keyer) and custom firmware (software keyer).
"""

__version__ = "0.1.0"

# Import main API classes
from .paddle_manager import PaddleManager
from .keyer_backends import (
    KeyerBackend,
    VailFirmwareBackend,
    CustomFirmwareBackend,
)
from .iambic_keyer import IambicKeyer  # Async version (for TCI)
from .iambic_keyer_sync import IambicKeyerSync  # Sync version (for USB_HID)
from .hid_reader import HIDReader

# Alias for backward compatibility
XiaoHIDReader = HIDReader

# Conditional MIDI import
try:
    from .midi_config import (
        VailMIDIConfig,
        frequency_to_midi_note,
        midi_note_to_frequency,
    )
    MIDI_AVAILABLE = True
except ImportError:
    MIDI_AVAILABLE = False
    VailMIDIConfig = None

__all__ = [
    # Version
    "__version__",
    
    # High-level API
    "PaddleManager",
    
    # Backend implementations
    "KeyerBackend",
    "VailFirmwareBackend",
    "CustomFirmwareBackend",
    
    # Components
    "IambicKeyer",  # Async version
    "IambicKeyerSync",  # Sync version
    "HIDReader",
    "XiaoHIDReader",  # Alias for backward compatibility
    
    # MIDI (if available)
    "VailMIDIConfig",
    "frequency_to_midi_note",
    "midi_note_to_frequency",
    "MIDI_AVAILABLE",
]
