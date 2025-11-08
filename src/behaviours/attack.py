"""Attack behaviors - pet attacks"""

from behaviours.base import Behavior


class Attack1Behavior(Behavior):
    """Pet performs attack animation 1"""
    
    NAME = "attack1"
    ANIMATION = "attack1"
    IS_LOOPING = False
    IS_MOVEMENT = False
    
    def get_duration(self):
        return 0  # Plays once
    
    def get_next_behavior(self):
        return 'idle'


class Attack2Behavior(Behavior):
    """Pet performs attack animation 2"""
    
    NAME = "attack2"
    ANIMATION = "attack2"
    IS_LOOPING = False
    IS_MOVEMENT = False
    
    def get_duration(self):
        return 0  # Plays once
    
    def get_next_behavior(self):
        return 'idle'