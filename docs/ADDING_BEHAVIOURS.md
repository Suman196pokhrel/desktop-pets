# Adding New Behaviors

Want to add custom behaviors like "reading a book", "coding", "dancing", or "hiding behind a rock"? This guide will show you how!

## 📚 Understanding the Behavior System

Behaviors are self-contained modules that define:
- What animation to play
- How long the behavior lasts
- How the pet moves (if at all)
- What behavior comes next
- How to react to mouse interactions

## 🎯 Step-by-Step Guide

### Step 1: Create Sprite Sheets

First, you need sprite sheets for your new behavior.

**File naming convention:**
```
BehaviorName_FrameCount.png
```

**Examples:**
- `Reading_6.png` - 6 frames of reading animation
- `Coding_8.png` - 8 frames of coding animation
- `Dancing_12.png` - 12 frames of dancing animation

Place the sprite in your character's directory:
```
sprites/owlet/Reading_6.png
```

### Step 2: Create Behavior Class

Create a new file in `src/behaviors/` for your behavior:

```bash
nano src/behaviors/reading.py
```

**Template:**
```python
"""Reading behavior - pet reads a book"""

import random
from .base import Behavior


class ReadingBehavior(Behavior):
    """Pet sits and reads a book"""
    
    # Required class attributes
    NAME = "reading"              # Unique identifier
    ANIMATION = "reading"         # Animation name (must match config)
    IS_LOOPING = True            # Does animation loop?
    IS_MOVEMENT = False          # Does pet move during this?
    
    def get_duration(self):
        """How long to read (in frames at 60 FPS)"""
        return random.randint(300, 600)  # 5-10 seconds
    
    def get_next_behavior(self):
        """What to do after reading"""
        # 70% chance to become idle, 30% to keep reading
        if random.random() < 0.7:
            return 'idle'
        else:
            return 'reading'
    
    def on_hover(self):
        """React to mouse hover while reading"""
        # Maybe look up from book?
        if random.random() < 0.3:
            return 'idle'  # Stop reading
        return None  # Keep reading
    
    def on_click(self):
        """React to being clicked while reading"""
        return 'jump'  # Startled! Jump up
```

### Step 3: Register Behavior

Add your behavior to `src/behaviors/__init__.py`:

```python
from .reading import ReadingBehavior

BEHAVIOR_REGISTRY = {
    'idle': IdleBehavior,
    'walk': WalkBehavior,
    'run': RunBehavior,
    'reading': ReadingBehavior,  # Add your behavior here!
    # ... other behaviors
}

__all__ = [
    # ... existing exports
    'ReadingBehavior',  # Export it
]
```

### Step 4: Add to Character Config

Edit `config.yaml` to include your new animation:

```yaml
sprites:
  characters:
    owlet:
      animations:
        idle: "Owlet_Monster_Idle_4.png"
        walk: "Owlet_Monster_Walk_6.png"
        reading: "Reading_6.png"  # Add your animation!
        # ... other animations
```

### Step 5: Test It!

Run the program:
```bash
./run.py
```

Your pet might randomly start reading! To force it, you can temporarily modify `idle.py`:

```python
def get_next_behavior(self):
    return 'reading'  # Always read after idle (for testing)
```

## 🎨 Advanced Examples

### Example 1: Coding Behavior

```python
"""Coding behavior - pet types on a laptop"""

from .base import Behavior


class CodingBehavior(Behavior):
    """Pet sits and codes furiously"""
    
    NAME = "coding"
    ANIMATION = "coding"
    IS_LOOPING = True
    IS_MOVEMENT = False
    
    def __init__(self, pet, config):
        super().__init__(pet, config)
        self.typing_speed = random.randint(2, 5)  # Custom attribute!
    
    def get_duration(self):
        # Code for 10-20 seconds
        return random.randint(600, 1200)
    
    def update(self, window_width):
        # Maybe spawn "code effect" particles?
        if random.random() < 0.05:
            self.pet.spawn_code_particle()  # You'd implement this
        
        return super().update(window_width)
    
    def get_next_behavior(self):
        # After coding, either take a break or keep going
        if random.random() < 0.6:
            return 'idle'  # Break time
        else:
            return 'walk'  # Walk around to think
    
    def on_hover(self):
        # Don't disturb while coding!
        return None
    
    def on_click(self):
        # Bug found! Get frustrated
        return 'hurt'
```

### Example 2: Hiding Behind Rock

```python
"""Hiding behavior - pet hides behind a rock"""

from .base import Behavior


class HidingBehavior(Behavior):
    """Pet hides behind a rock (scared)"""
    
    NAME = "hiding"
    ANIMATION = "hiding"
    IS_LOOPING = True
    IS_MOVEMENT = False
    
    def on_enter(self):
        """When entering hide state"""
        super().on_enter()
        # Maybe spawn rock sprite at pet location
        self.pet.show_rock = True
    
    def on_exit(self):
        """When leaving hide state"""
        self.pet.show_rock = False
    
    def get_duration(self):
        # Hide for 3-8 seconds
        return random.randint(180, 480)
    
    def get_next_behavior(self):
        # Peek out cautiously
        return 'idle'
    
    def on_hover(self):
        # Stay hidden if hovered
        return None
    
    def on_click(self):
        # Found! Run away!
        return 'run'
```

### Example 3: Dancing Behavior

```python
"""Dancing behavior - pet dances happily"""

from .base import Behavior


class DancingBehavior(Behavior):
    """Pet dances with joy!"""
    
    NAME = "dancing"
    ANIMATION = "dancing"
    IS_LOOPING = True
    IS_MOVEMENT = True  # Dancing involves slight movement
    
    def __init__(self, pet, config):
        super().__init__(pet, config)
        self.dance_direction = 1
        self.bob_timer = 0
    
    def update(self, window_width):
        # Bob side to side
        self.bob_timer += 1
        if self.bob_timer >= 20:
            self.dance_direction *= -1
            self.bob_timer = 0
        
        # Move slightly
        self.pet.x += 0.5 * self.dance_direction
        
        # Maybe spawn music notes/sparkles?
        if random.random() < 0.1:
            self.pet.spawn_sparkle()
        
        return super().update(window_width)
    
    def get_duration(self):
        # Dance for 5-15 seconds
        return random.randint(300, 900)
    
    def get_next_behavior(self):
        # Tired after dancing
        if random.random() < 0.7:
            return 'idle'  # Rest
        else:
            return 'walk'  # Keep the energy up!
    
    def on_hover(self):
        # Dance more when getting attention!
        return None  # Keep dancing
    
    def on_click(self):
        # Click to make them dance more
        return 'jump'  # Jump with excitement
```

## 🎓 Behavior Class Reference

### Required Attributes

```python
NAME = "behavior_name"      # Unique identifier
ANIMATION = "anim_name"     # Animation to use (from config)
IS_LOOPING = True/False     # Loop animation or play once?
IS_MOVEMENT = True/False    # Does pet move?
```

### Methods You Can Override

```python
def __init__(self, pet, config):
    """Constructor - initialize custom state"""
    
def on_enter(self):
    """Called when behavior starts"""
    
def on_exit(self):
    """Called when behavior ends"""
    
def update(self, window_width):
    """Called every frame - update behavior state"""
    
def get_duration(self):
    """Return how long behavior lasts (frames)"""
    
def get_next_behavior(self):
    """Return name of next behavior"""
    
def on_hover(self):
    """Handle mouse hover - return behavior name or None"""
    
def on_click(self):
    """Handle mouse click - return behavior name or None"""
    
def can_spawn_effects(self):
    """Return True if this behavior spawns particles"""
```

### Accessing Pet Properties

Inside your behavior, you can access:

```python
self.pet.x                  # X position
self.pet.y                  # Y position
self.pet.speed             # Movement speed
self.pet.direction         # -1 (left) or 1 (right)
self.pet.flip              # Is sprite flipped?
self.pet.is_hovered        # Is mouse over pet?
self.pet.is_scared         # Is pet scared?

# Methods you can call:
self.pet.spawn_dust()      # Spawn dust effect
self.pet.change_behavior(name)  # Force behavior change
```

### Configuration Access

```python
self.config['behavior']['speed_min']
self.config['interaction']['hover_reaction_chance']
# ... any config value
```

## 🎯 Tips & Best Practices

### 1. **Balanced Duration**
```python
# Too short (annoying)
return 30  # 0.5 seconds

# Good
return random.randint(180, 360)  # 3-6 seconds

# Too long (boring)
return 3600  # 1 minute
```

### 2. **Natural Transitions**
```python
def get_next_behavior(self):
    # Good: Related behaviors
    if self.pet.is_tired:
        return 'idle'  # Rest after activity
    else:
        return 'walk'  # Keep moving
    
    # Bad: Random jumps
    return random.choice(['death', 'attack', 'coding'])
```

### 3. **Personality Through Probabilities**
```python
def get_next_behavior(self):
    # Lazy personality
    actions = ['idle', 'walk', 'run']
    weights = [70, 25, 5]  # Mostly idle
    
    # Energetic personality
    actions = ['idle', 'walk', 'run']
    weights = [10, 40, 50]  # Mostly running!
```

### 4. **Contextual Reactions**
```python
def on_hover(self):
    # React differently based on current state
    if self.pet.is_reading:
        return None  # Ignore hover while focused
    else:
        return 'jump'  # React when idle
```

## 🔗 Related Files

- `src/behaviors/base.py` - Base class with full documentation
- `src/pet.py` - Pet class that uses behaviors
- `config.yaml` - Configuration reference

## ❓ FAQ

**Q: Can behaviors have custom animations?**  
A: Yes! Just add the sprite and reference it in your behavior's `ANIMATION` attribute.

**Q: Can I make pets interact with each other?**  
A: Currently no, but you could extend the Pet class to track nearby pets and create cooperative behaviors!

**Q: How do I add particle effects?**  
A: See `src/effects.py` for creating new effect types, then spawn them in your behavior's `update()` method.

**Q: Can behaviors have substates?**  
A: Yes! Use instance variables in your behavior class to track internal state.

## 🚀 Next Steps

Now that you know how to create behaviors:

1. Brainstorm fun behaviors for your pets
2. Create the sprite sheets (or find/commission them)
3. Implement the behavior class
4. Test and tweak!
5. Share your creations! 🎉

Happy coding! 🦉✨