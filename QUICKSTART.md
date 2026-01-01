# Vail Adapter Library - Quick Start

## ✅ What's Done

The `vail-adapter-lib` repository has been created at:
```
/home/tomas/Documents/Projekt/CW/vail-adapter-lib
```

**Structure:**
- ✅ Library package (`vail_adapter_lib/`)
- ✅ Example scripts (`examples/`)
- ✅ Documentation (README, DEVELOPMENT, SUBMODULE_GUIDE)
- ✅ Python package setup (setup.py, requirements.txt)
- ✅ Git repository initialized with initial commit
- ✅ MIT License

**Features:**
- ✅ PaddleManager with auto-detection
- ✅ VailFirmwareBackend (hardware keyer)
- ✅ CustomFirmwareBackend (software keyer)
- ✅ IambicKeyer implementation
- ✅ MIDI configuration (optional)
- ✅ USB HID reader

## 📋 Next Steps

### 1. Create GitHub Repository

```bash
# On GitHub:
# 1. Go to https://github.com/new
# 2. Repository name: vail-adapter-lib
# 3. Description: "Python library for XIAO SAMD21 CW paddle adapters"
# 4. Public or Private (recommend Public for sharing)
# 5. Do NOT initialize with README/License (we have them)
# 6. Click "Create repository"
```

### 2. Push to GitHub

```bash
cd /home/tomas/Documents/Projekt/CW/vail-adapter-lib

# Add remote (replace 'yourusername' with your GitHub username)
git remote add origin https://github.com/yourusername/vail-adapter-lib.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### 3. Test Library Locally

```bash
# Test basic usage
python3 examples/basic_usage.py

# Test async usage
python3 examples/async_usage.py

# Test MIDI configuration (if Vail firmware installed)
python3 examples/midi_config.py
```

### 4. Add to TCI Project as Submodule

```bash
cd /home/tomas/Documents/Projekt/CW/TCI

# Add submodule
git submodule add https://github.com/yourusername/vail-adapter-lib.git

# Initialize
git submodule update --init --recursive

# Commit
git add .gitmodules vail-adapter-lib/
git commit -m "Add vail-adapter-lib as submodule"
git push
```

### 5. Refactor TCI to Use Library

Modify `main.py`:
```python
import sys
sys.path.insert(0, 'vail-adapter-lib')
from vail_adapter_lib import PaddleManager

# Replace USBPaddleHandler with:
paddle_manager = PaddleManager(self.config)
if paddle_manager.initialize():
    # Use paddle_manager interface
```

### 6. Add to protocol_copy Project

```bash
cd /home/tomas/Documents/Projekt/CW/TCI/protocol_copy

# Add submodule
git submodule add https://github.com/yourusername/vail-adapter-lib.git

# Initialize and commit
git submodule update --init --recursive
git add .gitmodules vail-adapter-lib/
git commit -m "Add vail-adapter-lib as submodule"
```

### 7. Update protocol_copy Senders

Modify USB_HID senders to use PaddleManager instead of direct HID reading.

## 📝 Documentation Files

**README.md**: Main library documentation
- Features overview
- Installation instructions
- Quick start guide
- API reference
- Hardware setup
- Troubleshooting

**DEVELOPMENT.md**: Developer guide
- Directory structure
- Git workflow
- Version history
- Testing procedures
- Contributing guidelines

**SUBMODULE_GUIDE.md**: Git submodule integration
- How to add submodule to projects
- How to update submodule
- How to work on submodule code
- Best practices
- Troubleshooting

## 🧪 Testing Checklist

Before pushing to GitHub:

- [ ] Test basic_usage.py (paddle reading works)
- [ ] Test async_usage.py (asyncio integration works)
- [ ] Test midi_config.py (MIDI configuration works with Vail firmware)
- [ ] Verify auto-detection (MIDI device present = Vail, absent = custom)
- [ ] Check that all imports work correctly
- [ ] Verify documentation links are valid

## 🔧 Development Commands

```bash
cd /home/tomas/Documents/Projekt/CW/vail-adapter-lib

# Show status
git status

# Show log
git log --oneline

# Create branch
git checkout -b feature/my-feature

# Commit changes
git add .
git commit -m "Description"

# Push branch
git push origin feature/my-feature

# Tag version
git tag v0.1.0
git push origin v0.1.0
```

## 📦 Package Installation

As editable package (for development):
```bash
pip install -e /home/tomas/Documents/Projekt/CW/vail-adapter-lib

# With MIDI support
pip install -e /home/tomas/Documents/Projekt/CW/vail-adapter-lib[midi]
```

From GitHub (after pushing):
```bash
pip install git+https://github.com/yourusername/vail-adapter-lib.git
```

## 🎯 Integration Priority

**Phase 1: Setup** (Now)
1. ✅ Create library structure
2. ⏳ Push to GitHub
3. ⏳ Test examples locally

**Phase 2: TCI Integration**
1. ⏳ Add as submodule to TCI
2. ⏳ Refactor main.py to use PaddleManager
3. ⏳ Test full TCI functionality
4. ⏳ Remove old vail_config.py and usb_paddle_handler.py

**Phase 3: protocol_copy Integration**
1. ⏳ Add as submodule to protocol_copy
2. ⏳ Update cw_xiao_sender_tcp_ts.py
3. ⏳ Update cw_xiao_sender_udp_ts.py
4. ⏳ Update cw_xiao_sender_web.py
5. ⏳ Test all senders

**Phase 4: Enhancement**
1. ⏳ Add unit tests
2. ⏳ Add CI/CD pipeline
3. ⏳ Consider PyPI publication
4. ⏳ Add more examples

## 💡 Tips

- **Commit often**: Small, focused commits are easier to manage
- **Test before pushing**: Always test changes locally first
- **Document changes**: Update README when adding features
- **Version tags**: Use semantic versioning (v0.1.0, v0.2.0, etc.)
- **Keep submodules updated**: Regularly sync submodules in parent projects

## 🆘 Help

For detailed guides, see:
- [README.md](README.md) - Library usage
- [DEVELOPMENT.md](DEVELOPMENT.md) - Development workflow
- [SUBMODULE_GUIDE.md](SUBMODULE_GUIDE.md) - Git submodule integration

## 📧 Contact

Library Author: Tomas
Based on TCI CW Controller project
