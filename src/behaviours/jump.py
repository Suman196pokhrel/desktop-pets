"""Jump behavior - pet jumps in place"""

from behaviours.base import Behavior


class JumpBehavior(Behavior):
    """Pet performs a jump animation"""
    
    NAME = "jump"
    ANIMATION = "jump"
    IS_LOOPING = False  # Play once then return to idle
    IS_MOVEMENT = False
    
    def get_duration(self):
        """Jump animation plays once, no timer needed"""
        return 0  # Will finish when animation completes
    
    def get_next_behavior(self):
        """Return to idle after jumping"""
        return 'idle'