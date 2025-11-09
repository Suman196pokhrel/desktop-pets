"""Overlay window manager - handles the transparent overlay window"""

import random
import cairo
import gi

gi.require_version('Gtk', '3.0')
gi.require_version('Gdk', '3.0')
gi.require_version('GtkLayerShell', '0.1')

from gi.repository import Gtk, Gdk, GLib, GtkLayerShell
from .pet import Pet


class PetOverlay(Gtk.Window):
    """
    Transparent overlay window that displays pets.
    
    Uses GTK Layer Shell for proper Wayland integration.
    """
    
    def __init__(self, monitor_index, config, animations, effects):
        """
        Create an overlay for a specific monitor.
        
        Args:
            monitor_index: Index of the monitor to display on
            config: Configuration dictionary
            animations: Loaded animations for the character
            effects: Loaded effects sprites
        """
        super().__init__()
        
        self.monitor_index = monitor_index
        self.config = config
        self.animations = animations
        self.effects = effects

        
        # Initialize layer shell
        GtkLayerShell.init_for_window(self)
        

        # Configure layer shell
        GtkLayerShell.set_layer(self, GtkLayerShell.Layer.OVERLAY)
        
        # Set to specific monitor
        display = Gdk.Display.get_default()
        monitor = display.get_monitor(monitor_index)
        GtkLayerShell.set_monitor(self, monitor)


        
        geometry = monitor.get_geometry()
        print(f"  Monitor {monitor_index}: {monitor.get_model()}")
        print(f"    Position: ({geometry.x}, {geometry.y})")
        print(f"    Size: {geometry.width}x{geometry.height}")
        
        # Anchor to top of screen
        GtkLayerShell.set_anchor(self, GtkLayerShell.Edge.TOP, True)
        GtkLayerShell.set_anchor(self, GtkLayerShell.Edge.LEFT, True)
        GtkLayerShell.set_anchor(self, GtkLayerShell.Edge.RIGHT, True)
        GtkLayerShell.set_margin(self, GtkLayerShell.Edge.TOP, -15)  # Change 30 to whatever you want

        
        # Set margin from top
        margin_top = config['overlay']['margin_top']
        GtkLayerShell.set_margin(self, GtkLayerShell.Edge.TOP, margin_top)
        
        # Don't reserve space
        GtkLayerShell.set_exclusive_zone(self, -1)
        
        # Don't steal keyboard focus
        GtkLayerShell.set_keyboard_mode(self, GtkLayerShell.KeyboardMode.NONE)
        
        # Set namespace
        GtkLayerShell.set_namespace(self, f"desktop-pets-{monitor_index}")
        
        # Window setup
        self.set_decorated(False)
        self.set_app_paintable(True)
        
        # Make transparent
        screen = self.get_screen()
        visual = screen.get_rgba_visual()
        if visual and screen.is_composited():
            self.set_visual(visual)
        
        # Enable mouse events
        self.add_events(
            Gdk.EventMask.POINTER_MOTION_MASK |
            Gdk.EventMask.BUTTON_PRESS_MASK |
            Gdk.EventMask.LEAVE_NOTIFY_MASK
        )
        
        self.connect('motion-notify-event', self.on_mouse_move)
        self.connect('button-press-event', self.on_mouse_click)
        self.connect('realize', self.on_realize)
        
        # Create pets for this monitor
        self.pets = []
        pet_y = config['overlay']['pet_y_offset']
        for i in range(config['pets_per_monitor']):
            x_pos = random.randint(50, max(geometry.width - 100, 100))
            pet = Pet(config, animations, effects, x_pos, pet_y)
            self.pets.append(pet)
        
        print(f"    Created {len(self.pets)} pets")
        
        # Mouse tracking
        self.mouse_x = 0
        self.mouse_y = 0
        
        # Drawing area
        self.drawing_area = Gtk.DrawingArea()
        overlay_height = config['overlay']['height']
        self.drawing_area.set_size_request(-1, overlay_height)
        self.drawing_area.connect('draw', self.on_draw)
        self.add(self.drawing_area)
        
        # Start timers
        animation_interval = 1000 // config['performance']['animation_fps']
        input_interval = 1000 // config['performance']['input_update_fps']
        respawn_interval = config['behavior']['respawn_interval']
        
        GLib.timeout_add(animation_interval, self.update_animation)
        GLib.timeout_add(input_interval, self.update_input_region)
        GLib.timeout_add(respawn_interval, self.respawn_dead_pets)
        
        self.show_all()
    
    def on_realize(self, widget):
        """Called when window is realized - setup initial input region"""
        self.update_input_region()
    
    def update_input_region(self):
        """Update clickable regions to match pet positions"""
        window = self.get_window()
        if not window:
            return True
        
        # Create empty region (everything click-through)
        region = cairo.Region()
        
        # Add rectangle for each pet
        for pet in self.pets:
            if not pet.is_dead:
                x1, y1, x2, y2 = pet.get_bounds()
                padding = 5
                rect = cairo.RectangleInt(
                    int(x1 - padding),
                    int(y1 - padding),
                    int(x2 - x1 + padding * 2),
                    int(y2 - y1 + padding * 2)
                )
                region.union(cairo.Region(rect))
        
        # Apply input region
        window.input_shape_combine_region(region, 0, 0)
        
        return True
    
    def on_mouse_move(self, widget, event):
        """Handle mouse movement"""
        self.mouse_x = event.x
        self.mouse_y = event.y
        
        for pet in self.pets:
            if pet.contains_point(self.mouse_x, self.mouse_y):
                pet.on_hover()
        
        return False
    
    def on_mouse_click(self, widget, event):
        """Handle mouse clicks"""
        if event.button == 1:  # Left click
            for pet in self.pets:
                if pet.contains_point(event.x, event.y):
                    pet.on_click()
                    break
        return False
    
    def on_draw(self, widget, cr):
        """Render everything"""
        # Clear with transparent background
        cr.set_source_rgba(0, 0, 0, 0)
        cr.set_operator(cairo.Operator.SOURCE)
        cr.paint()
        
        # Draw all pets
        cr.set_operator(cairo.Operator.OVER)
        for pet in self.pets:
            pet.draw(cr)
        
        return False
    
    def update_animation(self):
        """Update all pets (called at animation FPS)"""
        width = self.drawing_area.get_allocated_width()
        
        for pet in self.pets:
            pet.update(width)
        
        self.queue_draw()
        return True
    
    def respawn_dead_pets(self):
        """Respawn any dead pets"""
        for pet in self.pets:
            pet.respawn()
        return True
