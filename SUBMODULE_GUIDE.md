# Vail Adapter Library - Git Submodule Integration Guide

## Overview

This guide explains how to integrate `vail-adapter-lib` into your projects using Git submodules.

## Initial Setup

### 1. Create GitHub Repository

1. Go to GitHub and create a new repository: `vail-adapter-lib`
2. Make it public (for easy sharing) or private
3. Do NOT initialize with README (we already have one)

### 2. Initialize and Push

```bash
cd /home/tomas/Documents/Projekt/CW/vail-adapter-lib

# Initialize Git
git init

# Add all files
git add .

# Initial commit
git commit -m "Initial commit: vail-adapter-lib v0.1.0

- PaddleManager with firmware auto-detection
- VailFirmwareBackend and CustomFirmwareBackend
- IambicKeyer software implementation
- MIDI configuration for Vail firmware
- HID reader for USB devices
- Example scripts and documentation
"

# Add remote (replace with your GitHub URL)
git remote add origin https://github.com/yourusername/vail-adapter-lib.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Integrating into TCI Project

### Step 1: Add Submodule

```bash
cd /home/tomas/Documents/Projekt/CW/TCI

# Add submodule
git submodule add https://github.com/yourusername/vail-adapter-lib.git

# Initialize submodule
git submodule update --init --recursive

# Commit submodule addition
git add .gitmodules vail-adapter-lib/
git commit -m "Add vail-adapter-lib as submodule"
git push
```

### Step 2: Update TCI Project Code

Modify `main.py` to use the library:

```python
import sys
sys.path.insert(0, 'vail-adapter-lib')

from vail_adapter_lib import PaddleManager

# In _initialize_usb_paddle method:
paddle_manager = PaddleManager(self.config)
if paddle_manager.initialize():
    # Use paddle_manager.read_paddles() etc.
```

### Step 3: Update TCI Requirements

Add to TCI's `requirements.txt`:
```
# Vail adapter MIDI configuration (optional)
mido>=1.3.0
python-rtmidi>=1.5.0
```

## Integrating into protocol_copy Project

### Step 1: Add Submodule

```bash
cd /home/tomas/Documents/Projekt/CW/TCI/protocol_copy

# Add submodule
git submodule add https://github.com/yourusername/vail-adapter-lib.git

# Initialize
git submodule update --init --recursive

# Commit
git add .gitmodules vail-adapter-lib/
git commit -m "Add vail-adapter-lib as submodule"
```

### Step 2: Update protocol_copy Code

Modify senders (e.g., `USB_HID/cw_xiao_sender_tcp_ts.py`):

```python
import sys
sys.path.insert(0, '../vail-adapter-lib')  # Adjust path as needed

from vail_adapter_lib import PaddleManager

# In main():
paddle_manager = PaddleManager(config)
paddle_manager.initialize()

while True:
    left, right = paddle_manager.read_paddles()
    # Process paddle input...
```

## Cloning Projects with Submodules

When someone clones TCI or protocol_copy:

```bash
# Clone with submodules
git clone --recursive https://github.com/yourusername/TCI.git

# Or if already cloned without --recursive:
cd TCI
git submodule update --init --recursive
```

## Updating Submodule

### In vail-adapter-lib Repository

Make changes and push:
```bash
cd /home/tomas/Documents/Projekt/CW/vail-adapter-lib
git checkout -b feature/my-feature
# Make changes...
git add .
git commit -m "Add new feature"
git push origin feature/my-feature
# Create PR, merge to main
```

### In TCI/protocol_copy Projects

Update to latest version:
```bash
cd /home/tomas/Documents/Projekt/CW/TCI

# Update submodule to latest commit
cd vail-adapter-lib
git checkout main
git pull origin main
cd ..

# Commit the submodule update
git add vail-adapter-lib
git commit -m "Update vail-adapter-lib to latest version"
git push
```

## Submodule Status

Check submodule status:
```bash
cd /home/tomas/Documents/Projekt/CW/TCI
git submodule status
```

Output shows commit hash and branch:
```
 abc123def456 vail-adapter-lib (heads/main)
```

## Working on Submodule

To make changes to the library while in TCI project:

```bash
cd /home/tomas/Documents/Projekt/CW/TCI/vail-adapter-lib

# Create branch
git checkout -b fix/bug-fix

# Make changes
# ... edit files ...

# Commit and push
git add .
git commit -m "Fix bug"
git push origin fix/bug-fix

# Go back to parent project
cd ..

# Update submodule reference if merged
cd vail-adapter-lib
git checkout main
git pull
cd ..
git add vail-adapter-lib
git commit -m "Update vail-adapter-lib with bug fix"
```

## Best Practices

### 1. **Pin to Stable Versions**

After major updates, consider using tags:
```bash
cd vail-adapter-lib
git tag v0.1.0
git push origin v0.1.0

# In parent project, checkout specific tag
git checkout tags/v0.1.0
```

### 2. **Document Dependencies**

In TCI README.md:
```markdown
## Dependencies

This project uses vail-adapter-lib as a Git submodule.
When cloning, use: `git clone --recursive`
```

### 3. **Test Before Updating**

Always test after updating submodule:
```bash
cd vail-adapter-lib
git pull origin main
cd ..
# Run tests to ensure compatibility
python3 -m pytest
# If tests pass, commit the update
```

## Troubleshooting

### Submodule Not Found

```bash
git submodule update --init --recursive
```

### Detached HEAD State

When submodule is in detached HEAD:
```bash
cd vail-adapter-lib
git checkout main
git pull origin main
cd ..
git add vail-adapter-lib
git commit -m "Update submodule to main branch"
```

### Remove Submodule

If you need to remove the submodule:
```bash
git submodule deinit -f vail-adapter-lib
git rm -f vail-adapter-lib
rm -rf .git/modules/vail-adapter-lib
git commit -m "Remove vail-adapter-lib submodule"
```

## Alternative: Python Package

Instead of submodule, you can install as package:

```bash
# From local directory
pip install -e /home/tomas/Documents/Projekt/CW/vail-adapter-lib

# Or from GitHub
pip install git+https://github.com/yourusername/vail-adapter-lib.git
```

Then in code:
```python
# No sys.path manipulation needed
from vail_adapter_lib import PaddleManager
```

However, submodules are preferred for this use case because:
- Source code available for debugging
- Easy to make changes across projects
- No package installation required
- Works in development environments

## Next Steps

1. Create GitHub repository for vail-adapter-lib
2. Push initial code
3. Add as submodule to TCI project
4. Test integration
5. Add as submodule to protocol_copy project
6. Test integration
7. Document usage in project READMEs
