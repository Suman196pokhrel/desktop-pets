"""Death and hurt behaviors"""

from behaviours.base import Behavior


class HurtBehavior(Behavior):
    """Pet gets hurt"""
    
    NAME = "hurt"
    ANIMATION = "hurt"
    IS_LOOPING = False
    IS_MOVEMENT = False
    
    def get_duration(self):
        return 0  # Plays once
    
    def get_next_behavior(self):
        return 'idle'


class DeathBehavior(Behavior):
    """Pet dies (will respawn after delay)"""
    
    NAME = "death"
    ANIMATION = "death"
    IS_LOOPING = False
    IS_MOVEMENT = False
    
    def get_duration(self):
        return 0  # Plays once
    
    def on_exit(self):
        """Mark pet as dead when death animation finishes"""
        self.pet.is_dead = True
    
    def get_next_behavior(self):
        # Doesn't transition, pet stays dead until respawned
        return None