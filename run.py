#!/usr/bin/env python3
"""
Desktop Pets - Animated pets for your Linux desktop

Main entry point for the application.
"""

import os
import sys
import yaml
import signal
import argparse
import atexit
from pathlib import Path

import gi
gi.require_version('Gtk', '3.0')
gi.require_version('Gdk', '3.0')
from gi.repository import Gtk, Gdk, GLib

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.sprite_loader import SpriteLoader
from src.overlay import PetOverlay

# PID file location
PID_FILE = Path.home() / '.cache' / 'desktop-pets.pid'


class DaemonManager:
    """Manages daemon mode for desktop pets"""
    
    @staticmethod
    def is_running():
        """Check if desktop pets is already running"""
        if not PID_FILE.exists():
            return False
        
        try:
            pid = int(PID_FILE.read_text().strip())
            # Check if process exists
            os.kill(pid, 0)
            return True
        except (ProcessLookupError, ValueError):
            # Process doesn't exist, remove stale pid file
            PID_FILE.unlink(missing_ok=True)
            return False
    
    @staticmethod
    def get_pid():
        """Get PID of running instance"""
        if PID_FILE.exists():
            try:
                return int(PID_FILE.read_text().strip())
            except ValueError:
                return None
        return None
    
    @staticmethod
    def write_pid():
        """Write current process PID to file"""
        PID_FILE.parent.mkdir(parents=True, exist_ok=True)
        PID_FILE.write_text(str(os.getpid()))
        print(f"✓ PID file created: {PID_FILE}")
    
    @staticmethod
    def remove_pid():
        """Remove PID file"""
        PID_FILE.unlink(missing_ok=True)
        print("✓ PID file removed")
    
    @staticmethod
    def stop_daemon():
        """Stop running daemon"""
        if not DaemonManager.is_running():
            print("❌ Desktop Pets is not running")
            return False
        
        pid = DaemonManager.get_pid()
        if pid:
            try:
                print(f"Stopping Desktop Pets (PID: {pid})...")
                os.kill(pid, signal.SIGTERM)
                
                # Wait a bit for graceful shutdown
                import time
                for i in range(10):
                    time.sleep(0.5)
                    if not DaemonManager.is_running():
                        print("✓ Desktop Pets stopped")
                        return True
                
                # Force kill if still running
                if DaemonManager.is_running():
                    print("⚠️  Forcing shutdown...")
                    os.kill(pid, signal.SIGKILL)
                    DaemonManager.remove_pid()
                    print("✓ Desktop Pets stopped (forced)")
                
                return True
            except ProcessLookupError:
                DaemonManager.remove_pid()
                print("✓ Desktop Pets was not running")
                return True
            except PermissionError:
                print("❌ Permission denied. Cannot stop Desktop Pets.")
                return False
        
        return False
    
    @staticmethod
    def show_status():
        """Show daemon status"""
        if DaemonManager.is_running():
            pid = DaemonManager.get_pid()
            print(f"✓ Desktop Pets is running (PID: {pid})")
            print(f"  PID file: {PID_FILE}")
            print(f"\nTo stop: ./run.py --stop")
            return True
        else:
            print("❌ Desktop Pets is not running")
            print(f"\nTo start: ./run.py")
            print(f"To start in background: ./run.py --daemon")
            return False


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


def print_tips(daemon_mode=False):
    """Print usage tips"""
    print("\n💡 Tips:")
    print("   • Hover over pets to see them react")
    print("   • Click on pets to interact with them")
    print("   • Edit config.yaml to customize behavior")
    if daemon_mode:
        print("   • Run './run.py --stop' to stop")
        print("   • Run './run.py --status' to check status")
    else:
        print("   • Press Ctrl+C to stop")
    print("=" * 60 + "\n")


def setup_signal_handlers():
    """Setup signal handlers for graceful shutdown"""
    def signal_handler(signum, frame):
        print("\n\n👋 Stopping Desktop Pets...")
        DaemonManager.remove_pid()
        Gtk.main_quit()
    
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

def daemonize():
    """Fork the process to run in background"""
    # Store the original working directory BEFORE forking
    original_dir = os.getcwd()
    
    try:
        # First fork
        pid = os.fork()
        if pid > 0:
            # Parent process, print info and exit
            print(f"✓ Desktop Pets started in background (PID: {pid})")
            print(f"  Use './run.py --stop' to stop")
            print(f"  Use './run.py --status' to check status")
            sys.exit(0)
    except OSError as e:
        print(f"✗ Fork failed: {e}")
        sys.exit(1)
    
    # Decouple from parent environment
    # DON'T change to / - stay in script directory!
    # os.chdir('/')  # <-- REMOVED THIS
    os.setsid()
    os.umask(0)
    
    # Second fork
    try:
        pid = os.fork()
        if pid > 0:
            sys.exit(0)
    except OSError as e:
        print(f"✗ Fork failed: {e}")
        sys.exit(1)
    
    # Make sure we're in the right directory
    os.chdir(original_dir)
    
    # Redirect standard file descriptors
    sys.stdout.flush()
    sys.stderr.flush()
    
    # Redirect to log file instead of /dev/null for debugging
    log_file = Path.home() / '.cache' / 'desktop-pets.log'
    log_file.parent.mkdir(parents=True, exist_ok=True)
    
    with open('/dev/null', 'r') as f:
        os.dup2(f.fileno(), sys.stdin.fileno())
    
    # Write stdout/stderr to log file so we can debug issues
    with open(log_file, 'a+') as f:
        os.dup2(f.fileno(), sys.stdout.fileno())
        os.dup2(f.fileno(), sys.stderr.fileno())

def main():
    """Main application entry point"""
    # Parse command line arguments
    parser = argparse.ArgumentParser(
        description='Desktop Pets - Animated desktop companions',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  ./run.py                 Run in foreground (interactive mode)
  ./run.py --daemon        Run in background (daemon mode)
  ./run.py --stop          Stop running daemon
  ./run.py --status        Check if running
  ./run.py --restart       Restart daemon
        """
    )
    parser.add_argument(
        '--daemon', '-d',
        action='store_true',
        help='Run in background as a daemon'
    )
    parser.add_argument(
        '--stop',
        action='store_true',
        help='Stop running daemon'
    )
    parser.add_argument(
        '--status',
        action='store_true',
        help='Check daemon status'
    )
    parser.add_argument(
        '--restart', '-r',
        action='store_true',
        help='Restart daemon (stop then start)'
    )

    parser.add_argument(
        '--log',
        action='store_true',
        help='Show daemon log file'
    )
    
    args = parser.parse_args()
    
    # Handle stop command
    if args.stop:
        sys.exit(0 if DaemonManager.stop_daemon() else 1)
    
    # Handle status command
    if args.status:
        sys.exit(0 if DaemonManager.show_status() else 1)

    # Handle log command
    if args.log:
        log_file = Path.home() / '.cache' / 'desktop-pets.log'
        if log_file.exists():
            print(f"=== Desktop Pets Log ===")
            print(log_file.read_text())
        else:
            print("No log file found")
        sys.exit(0)
    
    # Handle restart command
    if args.restart:
        if DaemonManager.is_running():
            DaemonManager.stop_daemon()
        args.daemon = True
    
    # Check if already running
    if DaemonManager.is_running():
        pid = DaemonManager.get_pid()
        print(f"❌ Desktop Pets is already running (PID: {pid})")
        print(f"   Use './run.py --stop' to stop it first")
        print(f"   Or use './run.py --restart' to restart")
        sys.exit(1)
    
    # Change to script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    # Daemonize if requested (before printing banner)
    if args.daemon:
        print("Starting Desktop Pets in daemon mode...")
        daemonize()
    
    # Print banner (only in foreground mode)
    if not args.daemon:
        print_banner()
    
    # Setup signal handlers
    setup_signal_handlers()
    
    # Register cleanup on exit
    atexit.register(DaemonManager.remove_pid)
    
    # Write PID file
    DaemonManager.write_pid()
    
    # Load configuration
    if not args.daemon:
        print("\n🔧 Loading configuration...")
    config = load_config()
    
    # Validate monitors
    if not args.daemon:
        print("🖥️  Detecting monitors...")
    display = Gdk.Display.get_default()
    n_monitors = display.get_n_monitors()
    if not args.daemon:
        print(f"   Found {n_monitors} monitor(s)")
    
    valid_monitors = validate_monitors(config)
    
    # Load sprites
    if not args.daemon:
        print(f"\n🎨 Loading sprites...")
    sprite_loader = SpriteLoader(config)
    
    character_name = config['sprites']['default_character']
    animations, effects = sprite_loader.load_character(character_name)
    
    # Verify sprites loaded
    if not animations or not any(anim.is_loaded() for anim in animations.values()):
        print("✗ Failed to load sprites!")
        sys.exit(1)
    
    if not args.daemon:
        print("✓ Sprites loaded successfully")
    
    # Print configuration info
    if not args.daemon:
        print_info(config, valid_monitors)
    
    # Create overlays for each monitor
    if not args.daemon:
        print(f"\n🪟 Creating overlays...")
    overlays = []
    for monitor_idx in valid_monitors:
        overlay = PetOverlay(monitor_idx, config, animations, effects)
        overlays.append(overlay)
    
    if not args.daemon:
        print("\n✅ Desktop Pets are running!")
        print_tips(daemon_mode=False)
    
    # Run main loop
    try:
        Gtk.main()
    except KeyboardInterrupt:
        if not args.daemon:
            print("\n\n👋 Stopping Desktop Pets...")
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        DaemonManager.remove_pid()


if __name__ == '__main__':
    main()