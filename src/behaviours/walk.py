"""Walk behavior - pet walks slowly"""

import random
from behaviours.base import Behavior


class WalkBehavior(Behavior):
    """Pet walks slowly across the screen"""
    
    NAME = "walk"
    ANIMATION = "walk"
    IS_LOOPING = True
    IS_MOVEMENT = True
    
    def get_duration(self):
        """Walk for a random duration"""
        min_dur, max_dur = self.config['behavior']['walk_duration']
        return random.randint(min_dur, max_dur)
    
    def update(self, window_width):
        """Move the pet while walking"""
        # Move at normal speed
        move_speed = self.pet.speed
        self.pet.x += move_speed * self.pet.direction
        
        # Bounce at edges
        if self.pet.x >= window_width - 32:
            self.pet.direction = -1
            self.pet.flip = True
        elif self.pet.x <= 0:
            self.pet.direction = 1
            self.pet.flip = False
        
        # Call parent update for timer
        return super().update(window_width)
    
    def get_next_behavior(self):
        """Transition to another behavior"""
        if random.random() < 0.7:
            return 'idle'
        else:
            return 'run'  # Sometimes speed up