"""Run behavior - pet runs fast with dust effects"""

import random
from behaviours.base import Behavior


class RunBehavior(Behavior):
    """Pet runs quickly, spawning dust effects"""
    
    NAME = "run"
    ANIMATION = "run"
    IS_LOOPING = True
    IS_MOVEMENT = True
    
    def __init__(self, pet, config):
        super().__init__(pet, config)
        self.dust_spawn_timer = 0
    
    def get_duration(self):
        """Run for a random duration"""
        min_dur, max_dur = self.config['behavior']['walk_duration']
        return random.randint(min_dur, max_dur)
    
    def update(self, window_width):
        """Move the pet while running and spawn dust"""
        # Move at increased speed
        move_speed = self.pet.speed * 2.5
        if self.pet.is_scared:
            move_speed *= 1.5  # Even faster when scared!
        
        self.pet.x += move_speed * self.pet.direction
        
        # Bounce at edges
        if self.pet.x >= window_width - 32:
            self.pet.direction = -1
            self.pet.flip = True
        elif self.pet.x <= 0:
            self.pet.direction = 1
            self.pet.flip = False
        
        # Spawn dust effects periodically
        self.dust_spawn_timer += 1
        if self.dust_spawn_timer >= 8:  # Every 8 frames
            self.pet.spawn_dust()
            self.dust_spawn_timer = 0
        
        # Call parent update for timer
        return super().update(window_width)
    
    def get_next_behavior(self):
        """Slow down or stop after running"""
        if self.pet.is_scared:
            # Keep running if scared
            return 'run'
        elif random.random() < 0.7:
            return 'idle'
        else:
            return 'walk'  # Sometimes slow down to walk
    
    def can_spawn_effects(self):
        """Running spawns dust effects"""
        return True