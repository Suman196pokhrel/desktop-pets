"""Sprite loading and animation frame management"""

import os
from gi.repository import GdkPixbuf


class SpriteSheet:
    """Handles loading and extracting frames from sprite sheets"""
    
    def __init__(self, filepath, frame_count, frame_width=32, frame_height=32):
        """
        Load a sprite sheet and extract individual frames.
        
        Args:
            filepath: Path to the sprite sheet image
            frame_count: Number of frames in the sprite sheet
            frame_width: Width of each frame in pixels
            frame_height: Height of each frame in pixels
        """
        self.filepath = filepath
        self.frame_width = frame_width
        self.frame_height = frame_height
        self.frames = []
        
        try:
            full_sheet = GdkPixbuf.Pixbuf.new_from_file(filepath)
            
            for i in range(frame_count):
                frame = GdkPixbuf.Pixbuf.new(
                    GdkPixbuf.Colorspace.RGB,
                    True,  # has_alpha
                    8,     # bits_per_sample
                    frame_width,
                    frame_height
                )
                full_sheet.copy_area(
                    i * frame_width, 0,  # src x, y
                    frame_width, frame_height,  # width, height
                    frame, 0, 0  # dest, dest_x, dest_y
                )
                self.frames.append(frame)
            
            print(f"  ✓ Loaded {len(self.frames)} frames from {os.path.basename(filepath)}")
        except Exception as e:
            print(f"  ✗ Error loading sprite sheet {filepath}: {e}")
            self.frames = []
    
    def get_frame(self, index):
        """Get a specific frame by index (wraps around if out of bounds)"""
        if not self.frames:
            return None
        return self.frames[index % len(self.frames)]
    
    def get_frame_count(self):
        """Get total number of frames"""
        return len(self.frames)
    
    def is_loaded(self):
        """Check if sprite sheet loaded successfully"""
        return len(self.frames) > 0


class SpriteLoader:
    """Manages loading sprites for different characters"""
    
    def __init__(self, config):
        """
        Initialize sprite loader with configuration.
        
        Args:
            config: Configuration dictionary from config.yaml
        """
        self.config = config
        self.sprite_dir = config['sprites']['sprite_dir']
        self.characters = config['sprites']['characters']
    
    def load_character(self, character_name):
        """
        Load all animations for a character.
        
        Args:
            character_name: Name of the character (e.g., 'owlet')
            
        Returns:
            Dictionary of animation_name -> SpriteSheet
        """
        if character_name not in self.characters:
            raise ValueError(f"Unknown character: {character_name}")
        
        char_config = self.characters[character_name]
        char_dir = os.path.join(self.sprite_dir, character_name)
        
        animations = {}
        
        print(f"Loading character: {character_name}")
        
        # Load each animation
        for anim_name, filename in char_config['animations'].items():
            filepath = os.path.join(char_dir, filename)
            
            # Parse frame count from filename (e.g., "Walk_6.png" -> 6 frames)
            frame_count = self._parse_frame_count(filename)
            
            sprite_sheet = SpriteSheet(
                filepath,
                frame_count,
                char_config.get('sprite_width', 32),
                char_config.get('sprite_height', 32)
            )
            
            animations[anim_name] = sprite_sheet
        
        # Load effects (dust, etc.)
        effects = {}
        if 'effects' in char_config:
            print(f"Loading effects for {character_name}")
            for effect_name, filename in char_config['effects'].items():
                filepath = os.path.join(char_dir, filename)
                frame_count = self._parse_frame_count(filename)
                
                sprite_sheet = SpriteSheet(
                    filepath,
                    frame_count,
                    char_config.get('sprite_width', 32),
                    char_config.get('sprite_height', 32)
                )
                
                effects[effect_name] = sprite_sheet
        
        return animations, effects
    
    def _parse_frame_count(self, filename):
        """
        Extract frame count from filename.
        
        Examples:
            "Walk_6.png" -> 6
            "Idle_4.png" -> 4
        """
        import re
        match = re.search(r'_(\d+)\.png$', filename)
        if match:
            return int(match.group(1))
        return 1  # Default to 1 frame if not found