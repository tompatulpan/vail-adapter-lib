# Vail Adapter Library

A Python library for interfacing with XIAO SAMD21 CW paddle adapters, supporting both Vail firmware (hardware keyer) and custom firmware (software keyer).

## Features

- **Dual firmware support**: Works with both Vail adapter firmware and custom firmware
- **Auto-detection**: Automatically detects which firmware is installed
- **MIDI configuration**: Control Vail firmware settings (keyer mode, speed, sidetone)
- **Backend abstraction**: Clean API for different keyer implementations
- **Async/sync compatible**: Works in both asyncio and synchronous contexts
- **USB HID reading**: Generic HID device interface for paddle input

## Installation

### As Git Submodule (Recommended)

```bash
cd your-project
git submodule add https://github.com/yourusername/vail-adapter-lib
git submodule update --init --recursive
```

Add to Python path in your code:
```python
import sys
sys.path.insert(0, 'vail-adapter-lib')
from vail_adapter_lib import PaddleManager
```

### As Python Package

```bash
cd vail-adapter-lib
pip install -e .
```

## Quick Start

### Basic Usage

```python
from vail_adapter_lib import PaddleManager

# Configuration
config = {
    'usb_hid': {
        'vendor_id': 0x2886,
        'product_id': 0x802f,
        'keyer_mode': 'straight'  # or 'iambic_a', 'iambic_b'
    },
    'vail_adapter': {
        'enabled': True,
        'keyer_mode': 8,  # Iambic B
        'speed_wpm': 25,
        'sidetone_note': 73,  # ~600 Hz
        'output_mode': 'keyboard'
    }
}

# Initialize paddle manager
paddle = PaddleManager(config)
if paddle.initialize():
    print(f"Detected firmware: {paddle.get_firmware_type()}")
    
    # Read paddle state
    left_pressed, right_pressed = paddle.read_paddles()
    print(f"Left: {left_pressed}, Right: {right_pressed}")
    
    # Check if Python keyer logic needed
    if paddle.needs_python_keyer():
        print("Using software iambic keyer")
    else:
        print("Using hardware keyer in firmware")
    
    paddle.close()
```

### With Async Code

```python
import asyncio
from vail_adapter_lib import PaddleManager

async def main():
    paddle = PaddleManager(config)
    paddle.initialize()
    
    while True:
        left, right = paddle.read_paddles()
        if left or right:
            print(f"Paddles: L={left} R={right}")
        await asyncio.sleep(0.001)  # 1ms polling

asyncio.run(main())
```

## Firmware Types

### Vail Adapter Firmware (Hardware Keyer)

**Features:**
- 9 keyer modes (passthrough, straight, bug, Ultimatic, Iambic A/B, keyahead)
- Hardware-precise timing (no jitter)
- MIDI configuration
- EEPROM settings storage
- USB HID keyboard output (Left/Right Ctrl)

**Download:** [Vail Adapter Releases](https://github.com/ropg/vail-adapter/releases)

**Firmware file:** `xiao_basic_pcb_v2.uf2` (for PCB v2 with switched TRRS jack)

**Configuration:**
```python
config = {
    'vail_adapter': {
        'enabled': True,
        'keyer_mode': 8,        # 0-9 (see modes below)
        'speed_wpm': 25,        # 5-60 WPM
        'sidetone_note': 73,    # MIDI note (0-127)
        'output_mode': 'keyboard'
    }
}
```

**Keyer Modes:**
- 0: Passthrough (no keyer)
- 1: Straight key (either paddle = key down)
- 2: Bug (auto dits on one side, manual dah on other)
- 3: Ultimatic
- 4: Iambic A
- 5: Iambic A (reversed paddles)
- 6: Iambic B
- 7: Iambic B (reversed paddles)
- 8: Iambic B (Vail style) **← Recommended**
- 9: Keyahead

### Custom Firmware (Software Keyer)

**Features:**
- Simple USB HID output (dit/dah buttons)
- Python handles iambic keyer logic
- Lower latency (no firmware processing)
- More control over timing

**Source:** Your custom Arduino firmware

**Configuration:**
```python
config = {
    'usb_hid': {
        'vendor_id': 0x2886,
        'product_id': 0x802f,
        'keyer_mode': 'iambic_b'  # or 'straight', 'iambic_a'
    },
    'vail_adapter': {
        'enabled': False  # Disable Vail firmware features
    }
}
```

## API Reference

### PaddleManager

High-level manager that auto-detects firmware and provides unified interface.

**Methods:**
- `__init__(config: dict)` - Create manager with configuration
- `initialize() -> bool` - Initialize and detect firmware, returns success
- `read_paddles() -> Tuple[bool, bool]` - Get (left, right) paddle state
- `needs_python_keyer() -> bool` - Check if software keyer needed
- `get_firmware_type() -> str` - Get "vail" or "custom"
- `close()` - Clean up resources

### KeyerBackend (Abstract Base Class)

**Methods:**
- `initialize(config: dict) -> bool` - Setup backend
- `read_paddles() -> Tuple[bool, bool]` - Read paddle state
- `needs_python_keyer() -> bool` - Whether Python keyer needed
- `close()` - Cleanup

**Implementations:**
- `VailFirmwareBackend` - For Vail adapter firmware
- `CustomFirmwareBackend` - For custom firmware

### VailMIDIConfig

MIDI configuration for Vail adapter firmware.

**Methods:**
- `find_vail_adapter() -> Optional[str]` - Find MIDI device name
- `open() -> bool` - Open MIDI port
- `set_keyer_mode(mode: int)` - Set keyer mode (0-9)
- `set_speed(wpm: int)` - Set speed (5-60 WPM)
- `set_sidetone_note(note: int)` - Set sidetone MIDI note (0-127)
- `set_output_mode(mode: str)` - Set "keyboard" or "midi" output
- `configure_adapter(config: dict)` - Apply all settings
- `close()` - Close MIDI port

**Helper Functions:**
- `frequency_to_midi_note(freq: float) -> int` - Convert Hz to MIDI note
- `midi_note_to_frequency(note: int) -> float` - Convert MIDI note to Hz

### IambicKeyer

Software iambic keyer for custom firmware.

**Methods:**
- `__init__(wpm: int, mode: str, on_element: callable, on_spacing: callable)`
- `process_paddles(dit: bool, dah: bool)` - Process paddle input
- `set_speed(wpm: int)` - Change speed

**Modes:**
- `"iambic_a"` - Iambic mode A
- `"iambic_b"` - Iambic mode B (with memory)

### HIDReader

Generic USB HID device reader.

**Methods:**
- `__init__(vendor_id: int, product_id: int, device_path: str)`
- `find_device() -> bool` - Search for device
- `open() -> bool` - Open device
- `read(timeout_ms: int) -> Optional[bytes]` - Read data
- `close()` - Close device

## Examples

See `examples/` directory:
- `basic_usage.py` - Simple paddle reading
- `async_usage.py` - Asyncio integration
- `midi_config.py` - Configure Vail firmware
- `software_keyer.py` - Using IambicKeyer

## Dependencies

**Required:**
- Python 3.9+

**Optional:**
- `mido>=1.3.0` - MIDI support (for Vail firmware configuration)
- `python-rtmidi>=1.5.0` - MIDI backend (recommended)

Install optional dependencies:
```bash
pip install mido python-rtmidi
```

Without MIDI support, the library still works but cannot configure Vail firmware settings (uses EEPROM defaults).

## Hardware Setup

### XIAO SAMD21 Connections

**For Vail Adapter PCB v2:**
- Left paddle: TRRS tip (when switched)
- Right paddle: TRRS ring
- Ground: TRRS sleeve

**For Custom Wiring:**
- Left paddle: D0 (SAMD21 pin)
- Right paddle: D1 (SAMD21 pin)
- Ground: GND

### Firmware Installation

**Vail Adapter Firmware:**
1. Download `xiao_basic_pcb_v2.uf2` from [releases](https://github.com/ropg/vail-adapter/releases)
2. Double-click XIAO reset button → appears as USB drive
3. Copy `.uf2` file to drive
4. XIAO reboots with new firmware

**Custom Firmware:**
1. Write Arduino sketch with USB HID keyboard library
2. Upload via Arduino IDE
3. Output Left Ctrl (0xE0) for dit, Right Ctrl (0xE4) for dah

## Troubleshooting

**"MIDI device not found"**
- Check `amidi -l` shows "Seeed XIAO M0"
- Install ALSA utils: `sudo apt install alsa-utils`
- Verify Vail firmware installed (not custom)

**"HID device not found"**
- Check `ls -l /dev/hidraw*` shows device
- Run `./install_udev.sh` for permissions
- Verify XIAO connected and recognized

**"Paddles not responding"**
- Check firmware type matches configuration
- Verify paddle wiring (continuity test)
- Test with `examples/basic_usage.py`

**Auto-detection chooses wrong firmware**
- Manually specify in configuration:
  ```python
  config['vail_adapter']['enabled'] = True  # Force Vail firmware
  # or
  config['vail_adapter']['enabled'] = False  # Force custom firmware
  ```

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Add tests for new features
4. Submit a pull request

## License

MIT License - See LICENSE file

## Credits

- **Vail adapter firmware**: [ropg/vail-adapter](https://github.com/ropg/vail-adapter)
- **Original TCI integration**: TCI CW Controller project
- **HID reading**: Based on XIAO SAMD21 USB HID implementation

## Related Projects

- [TCI CW Controller](../TCI) - ExpertSDR3 CW controller using this library
- [Protocol Copy](../protocol_copy) - Duration-encoded CW protocol implementations
- [Vail Web Platform](https://vail.woozle.org/) - Web-based CW practice platform
