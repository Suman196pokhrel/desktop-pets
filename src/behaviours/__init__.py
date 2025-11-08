"""Behavior system for pets"""

from .base import Behavior
from .idle import IdleBehavior
from .walk import WalkBehavior
from .run import RunBehavior
from .jump import JumpBehavior
from .attack import Attack1Behavior, Attack2Behavior
from .death import DeathBehavior, HurtBehavior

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