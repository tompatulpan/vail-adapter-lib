#!/usr/bin/env python3
"""
Setup script for vail-adapter-lib
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
readme = Path(__file__).parent / "README.md"
long_description = readme.read_text() if readme.exists() else ""

setup(
    name="vail-adapter-lib",
    version="0.1.0",
    author="Tomas",
    description="Python library for XIAO SAMD21 CW paddle adapters (Vail firmware and custom firmware)",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/tompatulpan/vail-adapter-lib",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Communications :: Ham Radio",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.9",
    install_requires=[
        # Core dependencies (none - keep it lightweight)
    ],
    extras_require={
        "midi": [
            "mido>=1.3.0",
            "python-rtmidi>=1.5.0",
        ],
        "dev": [
            "pytest>=7.0",
            "pytest-asyncio>=0.21",
            "black>=23.0",
            "mypy>=1.0",
        ],
    },
    # CLI removed - use examples/midi_config.py for configuration
    # entry_points={
    #     "console_scripts": [
    #         "vail-adapter-config=vail_adapter_lib.cli:main",
    #     ],
    # },
    include_package_data=True,
    zip_safe=False,
)
