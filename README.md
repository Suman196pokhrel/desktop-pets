# 🦉 Desktop Pets

Animated desktop companions for Linux! Watch cute pixel art characters walk, run, jump, and interact on your screen.

![Desktop Pets Demo](https://img.shields.io/badge/status-active-success)
![License](https://img.shields.io/badge/license-MIT-blue)
![Python](https://img.shields.io/badge/python-3.8+-blue)

## ✨ Features

- 🎮 **Smooth animations** - 60 FPS animations with sprite sheets
- 🖱️ **Interactive** - Click and hover to interact with your pets
- 🪟 **Multi-monitor support** - Show pets on any combination of monitors
- 💨 **Particle effects** - Dust clouds, sparkles, and more
- 🔧 **Highly configurable** - YAML configuration file
- 🧩 **Modular design** - Easy to add new behaviors and characters
- 🎨 **Wayland native** - Uses GTK Layer Shell for proper overlay
- ⚡ **Lightweight** - Minimal resource usage

## 📸 Screenshots

*(Add your screenshots here!)*

## 🚀 Quick Start

### Prerequisites

- Linux with Wayland compositor (tested on Hyprland)
- Python 3.8+
- GTK 3
- GTK Layer Shell

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/desktop-pets.git
   cd desktop-pets
   ```

2. **Run the setup script:**
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```

3. **Run Desktop Pets:**
   ```bash
   ./run.py
   ```

   Or:
   ```bash
   python3 run.py
   ```

## ⚙️ Configuration

Edit `config.yaml` to customize your pets:

```yaml
# Which monitors to show pets on
active_monitors: [0, 1]  # [0] = first monitor, [1] = second, etc.

# Number of pets per monitor
pets_per_monitor: 3

# Animation and behavior settings
behavior:
  speed_min: 1.0
  speed_max: 2.5
  idle_duration: [60, 180]
  # ... and more!
```

See `config.yaml` for all available options.

## 🎨 Available Characters

Currently includes:
- **Owlet Monster** - A cute owl-like creature

## 🎭 Behaviors

Pets can perform various actions:

- 😴 **Idle** - Standing and breathing
- 🚶 **Walk** - Slow movement
- 🏃 **Run** - Fast movement with dust effects
- 🦘 **Jump** - Jumping in place
- ⚔️ **Attack** - Two different attack animations
- 💔 **Hurt** - Getting hurt
- 💀 **Death** - Dies and respawns after a delay

## 🔧 Adding New Behaviors

Want to add custom behaviors like "reading a book" or "dancing"?

See [docs/ADDING_BEHAVIORS.md](docs/ADDING_BEHAVIORS.md) for a complete guide!

Quick example:

1. Create `src/behaviors/reading.py`:
   ```python
   from .base import Behavior
   
   class ReadingBehavior(Behavior):
       NAME = "reading"
       ANIMATION = "reading"
       IS_LOOPING = True
       IS_MOVEMENT = False
       
       def get_duration(self):
           return random.randint(300, 600)  # Read for 5-10 seconds
       
       def get_next_behavior(self):
           return 'idle'
   ```

2. Add to `src/behaviors/__init__.py`
3. Add sprite to character config
4. Done! 🎉

## 🖼️ Adding New Characters

1. Create a new directory in `sprites/` (e.g., `sprites/cat/`)
2. Add sprite sheets following the naming convention: `Action_FrameCount.png`
3. Add character configuration to `config.yaml`
4. Set as default character or create multiple pet types!

## 📁 Project Structure

```
desktop-pets/
├── run.py                 # Main entry point
├── config.yaml            # Configuration file
├── setup.sh              # Installation script
├── requirements.txt      # Python dependencies
├── src/
│   ├── pet.py            # Pet class
│   ├── sprite_loader.py  # Sprite loading
│   ├── overlay.py        # Window management
│   ├── effects.py        # Particle effects
│   └── behaviors/        # Behavior modules
│       ├── base.py       # Base behavior class
│       ├── idle.py       # Idle behavior
│       ├── walk.py       # Walking behavior
│       └── ...           # More behaviors
├── sprites/              # Character sprites
│   └── owlet/           # Owlet Monster sprites
└── docs/                # Documentation
    └── ADDING_BEHAVIORS.md
```

## 🎮 Controls

- **Hover** over a pet to make it react
- **Click** on a pet to trigger random actions:
  - Run away (scared)
  - Attack
  - Get hurt

## 🐛 Troubleshooting

### Pets not visible
- Make sure you have a compositor running
- Check that GTK Layer Shell is installed: `pacman -Q gtk-layer-shell`
- Verify monitor indices in `config.yaml`

### Clicks not working on waybar
- Input regions are automatically set to only capture clicks on pets
- Make sure `update_input_region()` is being called

### Performance issues
- Reduce `pets_per_monitor` in config
- Lower `animation_fps` in config
- Disable particle effects

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

- 🎨 Create new character sprites
- 🎭 Add new behaviors
- 🐛 Report bugs
- 📝 Improve documentation
- ⭐ Star the project!

## 📝 License

MIT License - see LICENSE file for details.

## 🙏 Credits

- Owlet Monster sprites by [Original Artist] (add credit)
- Inspired by desktop pets/Shimeji

## 📧 Contact

Questions? Issues? Reach out!

- GitHub Issues: [your-repo-url/issues]
- Email: your-email@example.com

---

Made with ❤️ for the Linux desktop community