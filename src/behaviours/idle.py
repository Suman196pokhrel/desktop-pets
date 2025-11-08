"""Idle behavior - pet stands still and breathes"""

import random
from behaviours.base import Behavior


class IdleBehavior(Behavior):
    """Pet is idle, just breathing/standing"""
    
    NAME = "idle"
    ANIMATION = "idle"
    IS_LOOPING = True
    IS_MOVEMENT = False
    
    def get_duration(self):
        """Idle for a random duration"""
        min_dur, max_dur = self.config['behavior']['idle_duration']
        return random.randint(min_dur, max_dur)
    
    def get_next_behavior(self):
        """Choose next action after idling"""
        # Define possible transitions and their weights
        if self.pet.is_hovered:
            # More playful when hovered
            actions = ['jump', 'attack1', 'walk']
            weights = [40, 30, 30]
        else:
            # Normal behavior
            actions = ['walk', 'run', 'jump', 'attack1', 'attack2']
            weights = [40, 20, 15, 15, 10]
        
        return random.choices(actions, weights=weights)[0]
    
    def on_hover(self):
        """React cutely to hover"""
        if random.random() < self.config['interaction']['hover_reaction_chance']:
            return 'jump'
        return None