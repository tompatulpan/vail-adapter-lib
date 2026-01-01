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
from .iambic_keyer import IambicKeyer
from .hid_reader import HIDReader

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
    "IambicKeyer",
    "HIDReader",
    
    # MIDI (if available)
    "VailMIDIConfig",
    "frequency_to_midi_note",
    "midi_note_to_frequency",
    "MIDI_AVAILABLE",
]
