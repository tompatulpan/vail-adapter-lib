# Vail Adapter Library - Project Documentation

## Directory Structure

```
vail-adapter-lib/
├── vail_adapter_lib/          # Main library package
│   ├── __init__.py            # Public API exports
│   ├── paddle_manager.py      # High-level PaddleManager
│   ├── keyer_backends.py      # Backend implementations
│   ├── iambic_keyer.py        # Software iambic keyer
│   ├── hid_reader.py          # USB HID device reader
│   └── midi_config.py         # MIDI configuration for Vail firmware
├── examples/                  # Usage examples
│   ├── basic_usage.py         # Simple paddle reading
│   ├── async_usage.py         # Asyncio integration
│   ├── midi_config.py         # Configure Vail firmware
│   └── software_keyer.py      # Using IambicKeyer
├── setup.py                   # Python package setup
├── requirements.txt           # Dependencies
├── LICENSE                    # MIT License
└── README.md                  # Main documentation
```

## Git Setup

This library is designed to be used as a Git submodule in other projects.

### Initialize Git Repository

```bash
cd /home/tomas/Documents/Projekt/CW/vail-adapter-lib
git init
git add .
git commit -m "Initial commit: vail-adapter-lib v0.1.0"
```

### Create Remote Repository

1. Create repository on GitHub: `vail-adapter-lib`
2. Add remote and push:

```bash
git remote add origin https://github.com/yourusername/vail-adapter-lib.git
git branch -M main
git push -u origin main
```

## Using as Git Submodule

### In TCI Project

```bash
cd /home/tomas/Documents/Projekt/CW/TCI
git submodule add https://github.com/yourusername/vail-adapter-lib.git
git submodule update --init --recursive
```

In Python code:
```python
import sys
sys.path.insert(0, 'vail-adapter-lib')
from vail_adapter_lib import PaddleManager
```

### In protocol_copy Project

```bash
cd /home/tomas/Documents/Projekt/CW/TCI/protocol_copy
git submodule add https://github.com/yourusername/vail-adapter-lib.git
git submodule update --init --recursive
```

## Installation as Python Package

For development:
```bash
cd vail-adapter-lib
pip install -e .
```

With MIDI support:
```bash
pip install -e .[midi]
```

With development tools:
```bash
pip install -e .[dev]
```

## Development Workflow

### Adding New Features

1. Create feature branch:
   ```bash
   git checkout -b feature/my-feature
   ```

2. Make changes, test, commit:
   ```bash
   git add .
   git commit -m "Add new feature"
   ```

3. Push and create PR:
   ```bash
   git push origin feature/my-feature
   ```

### Updating Submodules in Projects

When library is updated:

```bash
# In TCI or protocol_copy project
cd vail-adapter-lib
git pull origin main
cd ..
git add vail-adapter-lib
git commit -m "Update vail-adapter-lib submodule"
```

## Testing

Run examples to verify functionality:

```bash
# Basic usage
python3 examples/basic_usage.py

# Async usage
python3 examples/async_usage.py

# MIDI configuration
python3 examples/midi_config.py
```

## Version History

- **v0.1.0** (2026-01-01): Initial release
  - PaddleManager with auto-detection
  - VailFirmwareBackend and CustomFirmwareBackend
  - IambicKeyer implementation
  - MIDI configuration support
  - HID reader
  - Example scripts

## Future Enhancements

- [ ] Add unit tests (pytest)
- [ ] Add type hints validation (mypy)
- [ ] Add CI/CD pipeline (GitHub Actions)
- [ ] Publish to PyPI
- [ ] Add more keyer modes (Ultimatic, Bug, etc.)
- [ ] Add network paddle support (UDP)
- [ ] Add GUI configuration tool
- [ ] Add logging configuration
- [ ] Add performance benchmarks

## Contributing

1. Fork the repository
2. Create feature branch
3. Make changes with tests
4. Submit pull request

## License

MIT License - see LICENSE file

## Credits

Based on:
- [TCI CW Controller](../TCI) - Original integration
- [Vail Adapter Firmware](https://github.com/ropg/vail-adapter) - Hardware keyer firmware
- XIAO SAMD21 USB HID implementation
