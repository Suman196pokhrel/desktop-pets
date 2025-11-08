"""Particle effects like dust, sparkles, etc."""

from gi.repository import Gdk


class Effect:
    """Base class for visual effects"""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.alive = True
    
    def update(self):
        """Update effect state - override in subclasses"""
        pass
    
    def draw(self, cr):
        """Draw effect - override in subclasses"""
        pass


class DustEffect(Effect):
    """Dust cloud particle effect for running"""
    
    def __init__(self, x, y, dust_sprite_sheet, frames_per_animation=4):
        super().__init__(x, y)
        self.dust_sprites = dust_sprite_sheet
        self.frame_index = 0
        self.frame_delay = 0
        self.frames_per_animation = frames_per_animation
    
    def update(self):
        """Animate the dust effect"""
        self.frame_delay += 1
        if self.frame_delay >= self.frames_per_animation:
            self.frame_delay = 0
            self.frame_index += 1
            if self.frame_index >= self.dust_sprites.get_frame_count():
                self.alive = False
    
    def draw(self, cr):
        """Render the dust effect"""
        if not self.alive or not self.dust_sprites:
            return
        
        sprite = self.dust_sprites.get_frame(self.frame_index)
        if sprite:
            Gdk.cairo_set_source_pixbuf(cr, sprite, self.x, self.y)
            cr.paint()


class EffectManager:
    """Manages all active effects"""
    
    def __init__(self):
        self.effects = []
    
    def add_effect(self, effect):
        """Add a new effect"""
        self.effects.append(effect)
    
    def update(self):
        """Update all effects and remove dead ones"""
        # Update all effects
        for effect in self.effects:
            effect.update()
        
        # Remove dead effects
        self.effects = [e for e in self.effects if e.alive]
    
    def draw(self, cr):
        """Draw all active effects"""
        for effect in self.effects:
            effect.draw(cr)
    
    def clear(self):
        """Remove all effects"""
        self.effects.clear()
    
    def get_count(self):
        """Get number of active effects"""
        return len(self.effects)