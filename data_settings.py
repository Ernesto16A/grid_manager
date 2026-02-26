import pygame

# ==============================================================================
# 1. SYSTEM & WINDOW SETTINGS
# ==============================================================================
WIDTH = 1280
HEIGHT = 720
FPS = 60
TITLE = "Grid Architect"
FULLSCREEN = True
SAVE_FILE = "a_savegame.json"

# ==============================================================================
# 2. CONTROLS & INPUT MAPPING
# ==============================================================================
HOTKEYS = {
    "cancel":           pygame.K_ESCAPE,
    "toggle_inventory": pygame.K_e,
    "inventory_tab":    pygame.K_q,
}

# ==============================================================================
# 3. WORLD & PHYSICS SETTINGS
# ==============================================================================
TILE_SIZE = 64
GRID_WIDTH = 50
GRID_HEIGHT = 50

PLAYER_SIZE = 32
PLAYER_SPEED = 6
DIAGONAL_MODIFIER = 0.707
PICKUP_RANGE = 20

# ==============================================================================
# 4. STARTING PLAYER STATE
# ==============================================================================
STARTING_STATE = {
    "pos": (WIDTH // 2, HEIGHT // 2),
    "stats": {
        "hp": 100,
        "water": 100,
        "food": 100
    },
    "inventory": {
        "wood": 20,
        "stone": 10,
        "crystal": 0
    }
}

# ==============================================================================
# 5. COLORS & THEMES
# ==============================================================================
COLORS = {
    "BACKGROUND": (20, 20, 20),
    "GRASS":      (34, 139, 34),
    "GRID":       (25, 100, 25),
    "PLAYER":     (255, 50, 50),
    "LUMBERYARD": (139, 69, 19),
    "STONE_QUARRY": (100, 100, 110),
    "WHITE":      (255, 255, 255),
    "UI_BLUE":    (50, 150, 255),
    "RED":        (255, 70, 70),
    "GREEN":      (60, 220, 100),
    "GRAY":       (100, 100, 100),
    "OVERLAY_RED": (150, 0, 0, 180), # Transparent dark red
    "YELLOW": (255, 255, 0),
}

# Bar colors for the Top-Middle UI
VITAL_COLORS = {
    "hp":    (230, 50, 50),   # Red
    "water": (50, 150, 255),  # Blue
    "food":  (255, 180, 50),  # Orange
    "bg":    (40, 40, 40)     # Dark background for empty bars
}

UI_THEME = {
    "PANEL_BG":     (30, 30, 35),
    "PANEL_BORDER": (100, 100, 100),
    "TAB_ACTIVE":   (60, 60, 75),
    "TAB_INACTIVE": (30, 30, 35),
    "TAB_BORDER":   (80, 80, 80),
    "ROW_BG":       (40, 40, 45),
    "ROW_SELECTED": (70, 70, 95),
    "BORDER_RADIUS": 12,
    "GHOST_ALPHA":  120
}

# ==============================================================================
# 6. UI LAYOUT & FONTS
# ==============================================================================
FONT_NAME = "Arial"
FONT_SIZE_LARGE = 36
FONT_SIZE_SMALL = 18
SIDE_PANEL_WIDTH = 350

UI_LAYOUT = {
    "SMOOTHING":    0.15,
    "SIDE_PADDING": 10,
    "BUTTON_GAP":   90,
    "KNOB_PADDING": 4,
    "SWITCH_W":     80,
    "SWITCH_H":     40
}

# ==============================================================================
# 7. DATA REGISTRIES (BLUEPRINTS & ITEMS)
# ==============================================================================
ITEM_DEFINITIONS = {
    "wood": {
        "display_name": "Oak Wood",
        "stack_size": 999,
        "color": COLORS["LUMBERYARD"]
    },
    "stone": {
        "display_name": "Rough Stone",
        "stack_size": 500,
        "color": COLORS["GRAY"]
    },
    "crystal": {
        "display_name": "Mana Crystal",
        "stack_size": 100,
        "color": (0, 255, 255)
    }
}

BUILDING_DEFINITIONS = {
    "lumberyard": {
        "name": "Lumberyard",
        "produced_item": "wood",
        "max_storage": 50,
        "spawn_speed": 2000,
        "unlock_cost": {"wood": 0},  # Starting building, free to unlock
        "required_items": {"wood": 5},
        "color": COLORS["LUMBERYARD"]
    },
    "quarry": {
        "name": "Stone Quarry",
        "produced_item": "stone",
        "max_storage": 30,
        "spawn_speed": 4000,
        "unlock_cost": {"wood": 15}, # Must pay 15 wood once to unlock
        "required_items": {"wood": 10},
        "color": COLORS["STONE_QUARRY"]
    },
    "well": {
        "name": "Water Well",
        "produced_item": "water",
        "max_storage": 20,
        "spawn_speed": 3000,
        "unlock_cost": {"wood": 10, "stone": 5},
        "required_items": {"stone": 10},
        "color": (50, 150, 255) # Blue
    }
}

# Ensure the Well is in the menu order
BUILD_MENU_ORDER = ["lumberyard", "quarry", "well"]

# ==============================================================================
# 8. SURVIVAL SETTINGS
# ==============================================================================
# Decay per frame (approx. 60 FPS)
# 0.01 per frame means -0.6 per second, draining 100 in ~166 seconds.
DECAY_RATES = {
    "food": 0.0005,
    "water": 0.0005
}
HEALTH_LOSS_RATE = 0.05 # HP lost per frame when starving or dehydrated