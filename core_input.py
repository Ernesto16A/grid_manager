import pygame
from data_settings import *


def handle_game_events(event, engine):
    """Processes keyboard and quit events."""
    if event.type == pygame.QUIT:
        engine.running = False

    if event.type == pygame.KEYDOWN:
        # Playing State Keys
        if engine.state == 'playing':
            if event.key == pygame.K_q:
                _toggle_inventory(engine, "buildings")
            elif event.key == pygame.K_e:
                _toggle_inventory(engine, "items")

        # Global Hotkeys
        if event.key == HOTKEYS["cancel"]:
            engine.handle_ui_action("BACK_LOGIC")


def handle_mouse_clicks(pos, button, engine):
    """Processes mouse clicks based on game state and UI position."""

    # 1. Menu/UI Button Interaction
    ui_action = engine.ui.get_click_action(pos, engine.state)
    if ui_action:
        engine.handle_ui_action(ui_action)
        return

    # 2. Side Console Interaction (Only if inventory is open)
    px = WIDTH - engine.ui.panel_width + engine.ui.offset_x
    if engine.show_inventory and pos[0] >= px:
        action = engine.ui.get_console_click(pos)

        if action and action != "TAB_CHANGE" and engine.ui.active_tab == "buildings":
            is_unlocked = action in engine.inventory.unlocked_blueprints

            if button == 1:  # LEFT CLICK
                if not is_unlocked:
                    # If locked, Left Click attempts to unlock AND select
                    if engine.inventory.unlock_blueprint(action):
                        engine.selected_building_type = action
                else:
                    # If already unlocked, Left Click just selects it for placement
                    engine.selected_building_type = action

            elif button == 3:  # RIGHT CLICK
                if is_unlocked:
                    # Only allow crafting via Right Click if already unlocked
                    if engine.inventory.craft_building(action):
                        engine.selected_building_type = action
                else:
                    # Optional: Provide feedback that you can't craft yet
                    print(f"Cannot craft {action}: Blueprint locked. Use Left-Click to unlock.")
        return

def _toggle_inventory(engine, tab):
    """Helper to flip inventory state or switch tabs."""
    if engine.show_inventory and engine.ui.active_tab == tab:
        engine.show_inventory = False
    else:
        engine.show_inventory, engine.ui.active_tab = True, tab