import json, os
from data_settings import *
from obj_inventory import Inventory
from world_manager import WorldManager


def save_to_file(inventory, world, ui_ref):
    """Serializes game objects into a JSON file."""
    data = {
        "resources": inventory.resources,
        "crafted_stock": inventory.crafted_stock,
        "unlocked_blueprints": inventory.unlocked_blueprints,  # Added persistence
        "player_stats": world.player.stats,
        **world.get_save_data()
    }
    try:
        with open(SAVE_FILE, "w") as f:
            json.dump(data, f, indent=4)
        ui_ref.trigger_save_message()
        print("Game Saved Successfully.")
    except Exception as e:
        print(f"Save failed: {e}")


def load_from_file(inventory, world):
    """Reads JSON data and injects it back into the live game objects."""
    if not os.path.exists(SAVE_FILE):
        print("No save file found.")
        return False

    try:
        with open(SAVE_FILE, "r") as f:
            data = json.load(f)

            # 1. Update Inventory State
            inventory.resources.update(data.get("resources", {}))
            inventory.crafted_stock.update(data.get("crafted_stock", {}))

            # 2. Update Unlocked Blueprints (overwrite the default list)
            if "unlocked_blueprints" in data:
                inventory.unlocked_blueprints = data["unlocked_blueprints"]

            # 3. Update player stats
            if "player_stats" in data:
                world.player.stats = data["player_stats"]

            # 4. Hand off the rest to world manager
            world.load_save_data(data)

        print("Game Loaded Successfully.")
        return True
    except Exception as e:
        print(f"Load failed: {e}")
        return False


def get_new_session():
    """Returns fresh instances for a new game, resetting everything to defaults."""
    # Create inventory with default starting resources
    inv = Inventory(initial_resources=STARTING_STATE["inventory"].copy())

    wm = WorldManager(inv)
    wm.player.stats = STARTING_STATE["stats"].copy()

    return inv, wm