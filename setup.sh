#!/bin/bash

# Desktop Pets Setup Script
# Installs dependencies and prepares the project

echo "================================================"
echo "🦉 Desktop Pets - Setup"
echo "================================================"
echo ""

# Check if running on a supported system
if ! command -v pacman &> /dev/null; then
    echo "⚠️  Warning: This script is designed for Arch-based systems"
    echo "   You may need to adapt package names for your distribution"
    echo ""
fi

# Check for Python
echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "✗ Python 3 is not installed!"
    echo "  Install with: sudo pacman -S python"
    exit 1
fi
echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Install system dependencies (Arch/Manjaro/EndeavourOS)
echo "Installing system dependencies..."
echo ""

PACKAGES=(
    "python-gobject"
    "gtk3"
    "gtk-layer-shell"
    "python-cairo"
    "python-yaml"
)

echo "Required packages:"
for pkg in "${PACKAGES[@]}"; do
    echo "  - $pkg"
done
echo ""

read -p "Install these packages? (y/n) " -n 1 -r
echo ""

if [[ $REPLY =~ ^[Yy]$ ]]; then
    sudo pacman -S --needed "${PACKAGES[@]}"
    
    if [ $? -eq 0 ]; then
        echo "✓ System dependencies installed"
    else
        echo "✗ Failed to install dependencies"
        exit 1
    fi
else
    echo "⚠️  Skipping system package installation"
    echo "   Make sure you have all required packages installed!"
fi

echo ""

# Install Python dependencies
echo "Installing Python dependencies..."
pip install --user -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✓ Python dependencies installed"
else
    echo "⚠️  Warning: Failed to install some Python dependencies"
    echo "   You may need to install them manually"
fi

echo ""

# Make run.py executable
chmod +x run.py
echo "✓ Made run.py executable"

echo ""
echo "================================================"
echo "✅ Setup complete!"
echo "================================================"
echo ""
echo "To run Desktop Pets:"
echo "  ./run.py"
echo ""
echo "Or:"
echo "  python3 run.py"
echo ""
echo "To configure:"
echo "  Edit config.yaml"
echo ""
echo "For help adding new behaviors:"
echo "  See docs/ADDING_BEHAVIORS.md"
echo ""