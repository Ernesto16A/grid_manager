# obj_inventory.py
from data_settings import ITEM_DEFINITIONS, BUILDING_DEFINITIONS


class Inventory:
    def __init__(self, initial_resources=None, initial_stock=None, unlocked=None):
        """
        Initializes inventory, crafted building stock, and unlocked blueprints.
        """
        # 1. Resources (Wood, Stone, etc.)
        self.resources = {name: 0 for name in ITEM_DEFINITIONS.keys()}
        if initial_resources:
            self.resources.update(initial_resources)

        # 2. Crafted Stock (Buildings ready to be placed)
        self.crafted_stock = {name: 0 for name in BUILDING_DEFINITIONS.keys()}
        if initial_stock:
            self.crafted_stock.update(initial_stock)

        # 3. Unlocked Blueprints (List of building keys the player can craft)
        # Default to free buildings if none provided
        self.unlocked_blueprints = unlocked if unlocked is not None else ["lumberyard"]

    def add_resource(self, r_type, amount):
        """Adds resources while respecting stack limits from settings."""
        if r_type in ITEM_DEFINITIONS:
            stack_limit = ITEM_DEFINITIONS[r_type]["stack_size"]
            self.resources[r_type] = min(self.resources[r_type] + amount, stack_limit)
            return True
        return False

    def can_afford(self, costs):
        """Checks if player has enough resources based on a cost dictionary."""
        for r_type, amount in costs.items():
            if self.resources.get(r_type, 0) < amount:
                return False
        return True

    def unlock_blueprint(self, b_type):
        """Spends unlock_cost to add building to unlocked_blueprints."""
        if b_type in self.unlocked_blueprints:
            return True  # Already unlocked

        if b_type in BUILDING_DEFINITIONS:
            costs = BUILDING_DEFINITIONS[b_type].get("unlock_cost", {})
            if self.spend_resources(costs):
                self.unlocked_blueprints.append(b_type)
                print(f"UNLOCKED: {b_type}")
                return True
        return False

    def can_afford_building(self, b_type):
        """Checks affordability. Returns False if locked or too expensive."""
        if b_type not in self.unlocked_blueprints:
            return False
        costs = BUILDING_DEFINITIONS[b_type]["required_items"]
        return self.can_afford(costs)

    def spend_resources(self, costs):
        """Deducts resources if affordable. Returns success boolean."""
        if self.can_afford(costs):
            for r_type, amount in costs.items():
                self.resources[r_type] -= amount
            return True
        return False

    def craft_building(self, b_type):
        """Deducts cost and adds +1 to stock if unlocked and affordable."""
        if b_type not in self.unlocked_blueprints:
            print(f"LOCKED: {b_type} must be unlocked first!")
            return False

        if b_type in BUILDING_DEFINITIONS:
            costs = BUILDING_DEFINITIONS[b_type]["required_items"]
            if self.spend_resources(costs):
                self.crafted_stock[b_type] = self.crafted_stock.get(b_type, 0) + 1
                return True
        return False

    def get_count(self, r_type):
        return self.resources.get(r_type, 0)

    @property
    def all_items(self):
        return self.resources