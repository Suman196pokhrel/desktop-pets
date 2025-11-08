#!/usr/bin/env python3
"""
Desktop Pets - Animated pets for your Linux desktop

Main entry point for the application.
"""

import os
import sys
import yaml
import gi

gi.require_version('Gtk', '3.0')
gi.require_version('Gdk', '3.0')

from gi.repository import Gtk, Gdk

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.sprite_loader import SpriteLoader
from src.overlay import PetOverlay


def load_config(config_path='config.yaml'):
    """Load configuration from YAML file"""
    try:
        with open(config_path, 'r') as f:
            config = yaml.safe_load(f)
        print("✓ Configuration loaded")
        return config
    except Exception as e:
        print(f"✗ Error loading config: {e}")
        sys.exit(1)


def validate_monitors(config):
    """Validate monitor configuration"""
    display = Gdk.Display.get_default()
    n_monitors = display.get_n_monitors()
    
    active_monitors = config['active_monitors']
    valid_monitors = []
    
    for monitor_idx in active_monitors:
        if monitor_idx >= n_monitors:
            print(f"⚠️  Warning: Monitor {monitor_idx} doesn't exist (only {n_monitors} available)")
        else:
            valid_monitors.append(monitor_idx)
    
    if not valid_monitors:
        print(f"✗ No valid monitors! Available monitors: 0-{n_monitors-1}")
        sys.exit(1)
    
    return valid_monitors


def print_banner():
    """Print startup banner"""
    print("=" * 60)
    print("🦉 Desktop Pets v1.0.0")
    print("   Animated desktop companions for Linux")
    print("=" * 60)


def print_info(config, monitors):
    """Print configuration info"""
    print(f"\n📋 Configuration:")
    print(f"   Character: {config['sprites']['default_character']}")
    print(f"   Monitors: {monitors}")
    print(f"   Pets per monitor: {config['pets_per_monitor']}")
    print(f"   Animation FPS: {config['performance']['animation_fps']}")


def print_tips():
    """Print usage tips"""
    print("\n💡 Tips:")
    print("   • Hover over pets to see them react")
    print("   • Click on pets to interact with them")
    print("   • Edit config.yaml to customize behavior")
    print("   • Press Ctrl+C to stop")
    print("=" * 60 + "\n")


def main():
    """Main application entry point"""
    # Change to script directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Print banner
    print_banner()
    
    # Load configuration
    print("\n🔧 Loading configuration...")
    config = load_config()
    
    # Validate monitors
    print("🖥️  Detecting monitors...")
    display = Gdk.Display.get_default()
    n_monitors = display.get_n_monitors()
    print(f"   Found {n_monitors} monitor(s)")
    
    valid_monitors = validate_monitors(config)
    
    # Load sprites
    print(f"\n🎨 Loading sprites...")
    sprite_loader = SpriteLoader(config)
    
    character_name = config['sprites']['default_character']
    animations, effects = sprite_loader.load_character(character_name)
    
    # Verify sprites loaded
    if not animations or not any(anim.is_loaded() for anim in animations.values()):
        print("✗ Failed to load sprites!")
        sys.exit(1)
    
    print("✓ Sprites loaded successfully")
    
    # Print configuration info
    print_info(config, valid_monitors)
    
    # Create overlays for each monitor
    print(f"\n🪟 Creating overlays...")
    overlays = []
    for monitor_idx in valid_monitors:
        overlay = PetOverlay(monitor_idx, config, animations, effects)
        overlays.append(overlay)
    
    print("\n✅ Desktop Pets are running!")
    print_tips()
    
    # Run main loop
    try:
        Gtk.main()
    except KeyboardInterrupt:
        print("\n\n👋 Stopping Desktop Pets...")
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()