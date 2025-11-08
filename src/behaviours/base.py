"""Base behavior class that all pet behaviors inherit from"""

import random


class Behavior:
    """
    Base class for pet behaviors.
    
    Each behavior represents a state the pet can be in (idle, walking, attacking, etc.)
    and defines how the pet should act in that state.
    """
    
    # Class attributes that subclasses should override
    NAME = "base"
    ANIMATION = "idle"
    IS_LOOPING = True  # Does the animation loop or play once?
    IS_MOVEMENT = False  # Does this behavior involve movement?
    
    def __init__(self, pet, config):
        """
        Initialize behavior.
        
        Args:
            pet: Reference to the Pet object
            config: Configuration dictionary from config.yaml
        """
        self.pet = pet
        self.config = config
        self.timer = 0
        self.finished = False
    
    def on_enter(self):
        """Called when pet enters this behavior"""
        self.timer = self.get_duration()
        self.finished = False
    
    def on_exit(self):
        """Called when pet exits this behavior"""
        pass
    
    def update(self, window_width):
        """
        Update behavior state (called every frame).
        
        Args:
            window_width: Width of the window (for boundary checking)
        
        Returns:
            Next behavior name (string) if transition needed, else None
        """
        self.timer -= 1
        
        if self.timer <= 0:
            self.finished = True
            return self.get_next_behavior()
        
        return None
    
    def get_duration(self):
        """
        Get how long this behavior should last (in frames).
        Override in subclasses for custom durations.
        """
        return random.randint(60, 180)
    
    def get_next_behavior(self):
        """
        Determine which behavior to transition to next.
        Override in subclasses for custom transitions.
        """
        return 'idle'
    
    def get_animation_name(self):
        """Get the animation to use for this behavior"""
        return self.ANIMATION
    
    def is_looping(self):
        """Whether the animation should loop"""
        return self.IS_LOOPING
    
    def requires_movement(self):
        """Whether this behavior involves movement"""
        return self.IS_MOVEMENT
    
    def can_spawn_effects(self):
        """Whether this behavior can spawn particle effects"""
        return False
    
    def on_hover(self):
        """
        Called when mouse hovers over pet during this behavior.
        Return behavior name to transition to, or None.
        """
        return None
    
    def on_click(self):
        """
        Called when pet is clicked during this behavior.
        Return behavior name to transition to, or None.
        """
        return None