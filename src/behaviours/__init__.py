"""Behavior system for pets"""

from behaviours.base import Behavior
from behaviours.idle import IdleBehavior
from behaviours.walk import WalkBehavior
from behaviours.run import RunBehavior
from behaviours.jump import JumpBehavior
from behaviours.attack import Attack1Behavior, Attack2Behavior
from behaviours.death import DeathBehavior, HurtBehavior

# Registry of all available behaviors
BEHAVIOR_REGISTRY = {
    'idle': IdleBehavior,
    'walk': WalkBehavior,
    'run': RunBehavior,
    'jump': JumpBehavior,
    'attack1': Attack1Behavior,
    'attack2': Attack2Behavior,
    'death': DeathBehavior,
    'hurt': HurtBehavior,
}

__all__ = [
    'Behavior',
    'IdleBehavior',
    'WalkBehavior',
    'RunBehavior',
    'JumpBehavior',
    'Attack1Behavior',
    'Attack2Behavior',
    'DeathBehavior',
    'HurtBehavior',
    'BEHAVIOR_REGISTRY',
]