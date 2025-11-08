"""Pet class - the main character with behavior-driven AI"""

import random
from gi.repository import Gdk
from .behaviors import BEHAVIOR_REGISTRY
from .effects import DustEffect


class Pet:
    """
    A pet character with animations and behaviors.
    
    Pets use a behavior system where each behavior (idle, walk, run, etc.)
    is a separate, pluggable module.
    """
    
    def __init__(self, config, animations, effects, x, y):
        """
        Initialize a pet.
        
        Args:
            config: Configuration dictionary from config.yaml
            animations: Dictionary of animation_name -> SpriteSheet
            effects: Dictionary of effect_name -> SpriteSheet
            x: Initial X position
            y: Initial Y position
        """
        self.config = config
        self.animations = animations
        self.effects_sprites = effects
        
        # Position and movement
        self.x = x
        self.y = y
        self.speed = random.uniform(
            config['behavior']['speed_min'],
            config['behavior']['speed_max']
        )
        self.direction = random.choice([-1, 1])
        self.flip = self.direction == -1
        
        # Animation state
        self.frame_index = 0
        self.frame_delay = 0
        self.frames_per_animation = config['behavior']['frames_per_animation']
        
        # Behavior system
        self.current_behavior = None
        self.behavior_name = 'idle'
        self.change_behavior('idle')
        
        # State flags
        self.is_dead = False
        self.is_hovered = False
        self.is_scared = False
        self.scared_timer = 0
        
        # Effects
        self.active_effects = []
    
    def change_behavior(self, behavior_name):
        """
        Change to a new behavior.
        
        Args:
            behavior_name: Name of the behavior (must be in BEHAVIOR_REGISTRY)
        """
        if behavior_name not in BEHAVIOR_REGISTRY:
            print(f"Warning: Unknown behavior '{behavior_name}', falling back to idle")
            behavior_name = 'idle'
        
        # Exit current behavior
        if self.current_behavior:
            self.current_behavior.on_exit()
        
        # Create and enter new behavior
        self.behavior_name = behavior_name
        behavior_class = BEHAVIOR_REGISTRY[behavior_name]
        self.current_behavior = behavior_class(self, self.config)
        self.current_behavior.on_enter()
        
        # Reset animation
        self.frame_index = 0
        self.frame_delay = 0
    
    def get_bounds(self):
        """Get bounding box for collision/click detection"""
        return (self.x, self.y, self.x + 32, self.y + 32)
    
    def contains_point(self, px, py):
        """Check if a point is inside the pet's bounds"""
        x1, y1, x2, y2 = self.get_bounds()
        return x1 <= px <= x2 and y1 <= py <= y2
    
    def on_hover(self):
        """Called when mouse hovers over the pet"""
        self.is_hovered = True
        
        # Let behavior handle hover
        if self.current_behavior:
            next_behavior = self.current_behavior.on_hover()
            if next_behavior:
                self.change_behavior(next_behavior)
    
    def on_click(self):
        """Called when pet is clicked"""
        # Get click action from config
        actions = list(self.config['interaction']['click_actions'].keys())
        weights = list(self.config['interaction']['click_actions'].values())
        action = random.choices(actions, weights=weights)[0]
        
        if action == 'run':
            # Special handling for scared run
            self.is_scared = True
            self.scared_timer = random.randint(120, 240)
            self.direction = random.choice([-1, 1])
            self.flip = self.direction == -1
        
        self.change_behavior(action)
    
    def spawn_dust(self):
        """Spawn a dust effect at the pet's feet"""
        if 'dust' not in self.effects_sprites:
            return
        
        dust_x = self.x + (20 if self.flip else 12)
        dust_y = self.y + 6
        dust_effect = DustEffect(dust_x, dust_y, self.effects_sprites['dust'])
        self.active_effects.append(dust_effect)
    
    def update(self, window_width):
        """
        Update pet state (called every frame).
        
        Args:
            window_width: Width of the window for boundary checking
        """
        if self.is_dead:
            return
        
        # Update scared state
        if self.is_scared:
            self.scared_timer -= 1
            if self.scared_timer <= 0:
                self.is_scared = False
        
        # Update active effects
        for effect in self.active_effects:
            effect.update()
        self.active_effects = [e for e in self.active_effects if e.alive]
        
        # Update current behavior
        if self.current_behavior:
            next_behavior = self.current_behavior.update(window_width)
            if next_behavior:
                self.change_behavior(next_behavior)
        
        # Update animation frame
        self.frame_delay += 1
        if self.frame_delay >= self.frames_per_animation:
            self.frame_delay = 0
            self.frame_index += 1
            
            # Get current animation
            anim_name = self.current_behavior.get_animation_name()
            current_anim = self.animations.get(anim_name)
            
            if current_anim and self.frame_index >= current_anim.get_frame_count():
                if self.current_behavior.is_looping():
                    self.frame_index = 0  # Loop animation
                else:
                    # One-shot animation finished
                    next_behavior = self.current_behavior.get_next_behavior()
                    if next_behavior:
                        self.change_behavior(next_behavior)
        
        # Random rare events
        if not self.is_hovered:
            if random.random() < self.config['behavior']['death_chance']:
                self.change_behavior('death')
            elif random.random() < self.config['behavior']['hurt_chance']:
                self.change_behavior('hurt')
        
        # Reset hover state (will be set again next frame if still hovering)
        self.is_hovered = False
    
    def draw(self, cr):
        """
        Render the pet.
        
        Args:
            cr: Cairo context
        """
        # Draw effects first (behind pet)
        for effect in self.active_effects:
            effect.draw(cr)
        
        # Draw pet sprite
        anim_name = self.current_behavior.get_animation_name()
        current_anim = self.animations.get(anim_name)
        
        if not current_anim:
            return
        
        sprite = current_anim.get_frame(self.frame_index)
        if not sprite:
            return
        
        if self.flip:
            # Flip sprite horizontally
            cr.save()
            cr.translate(self.x + sprite.get_width(), self.y)
            cr.scale(-1, 1)
            Gdk.cairo_set_source_pixbuf(cr, sprite, 0, 0)
            cr.paint()
            cr.restore()
        else:
            Gdk.cairo_set_source_pixbuf(cr, sprite, self.x, self.y)
            cr.paint()
    
    def respawn(self):
        """Respawn the pet if dead"""
        if self.is_dead:
            self.is_dead = False
            self.x = random.randint(50, 500)
            self.change_behavior('idle')