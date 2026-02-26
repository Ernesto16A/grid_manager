import pygame
from data_settings import *
from obj_entity import Entity, Building
from world_map import Map

class WorldManager:
    def __init__(self, inventory):
        self.inventory = inventory
        self.map = Map() # The visual painter (no longer stores data)

        # WORLD DATA: Moved here from world_map.py to support infinite dictionary logic
        self.buildings = {}

        start_pos = STARTING_STATE["pos"]
        self.player = Entity(start_pos[0], start_pos[1], PLAYER_SIZE, COLORS["PLAYER"])
        self.ox, self.oy = 0, 0

    def update(self, keys):
        self._handle_player_movement(keys)
        self._handle_building_logic()
        self._update_camera()
        self.update_vitals()

    def _handle_player_movement(self, keys):
        dx = (keys[pygame.K_d] - keys[pygame.K_a]) * PLAYER_SPEED
        dy = (keys[pygame.K_s] - keys[pygame.K_w]) * PLAYER_SPEED

        if dx != 0 and dy != 0:
            dx *= DIAGONAL_MODIFIER
            dy *= DIAGONAL_MODIFIER

        self.player.move(dx, 0)
        self._check_collisions(dx, 0)
        self.player.move(0, dy)
        self._check_collisions(0, dy)

    def _check_collisions(self, dx, dy):
        # Fixed: Checking self.buildings instead of self.map.buildings
        for b in self.buildings.values():
            if self.player.rect.colliderect(b.rect):
                if dx > 0: self.player.rect.right = b.rect.left
                if dx < 0: self.player.rect.left = b.rect.right
                if dy > 0: self.player.rect.bottom = b.rect.top
                if dy < 0: self.player.rect.top = b.rect.bottom

    def _handle_building_logic(self):
        pickup_range = self.player.rect.inflate(PICKUP_RANGE, PICKUP_RANGE)
        # Fixed: Iterating self.buildings
        for building in self.buildings.values():
            building.update()
            if pickup_range.colliderect(building.rect):
                if building.stored_resources > 0:
                    self.inventory.add_resource(building.production_type, building.stored_resources)
                    building.stored_resources = 0

    def _update_camera(self):
        self.ox = self.player.rect.centerx - WIDTH // 2
        self.oy = self.player.rect.centery - HEIGHT // 2

    def request_placement(self, mx, my, b_type):
        gx, gy = (mx + self.ox) // TILE_SIZE, (my + self.oy) // TILE_SIZE
        target_rect = pygame.Rect(gx * TILE_SIZE, gy * TILE_SIZE, TILE_SIZE, TILE_SIZE)

        # BLOCK placement if player is inside the target tile
        if self.player.rect.colliderect(target_rect):
            return False

        if self.inventory.crafted_stock.get(b_type, 0) > 0:
            if (gx, gy) not in self.buildings:
                self.buildings[(gx, gy)] = Building(gx, gy, b_type)
                self.inventory.crafted_stock[b_type] -= 1
                return True
        return False

    def request_demolish(self, mx, my):
        gx, gy = (mx + self.ox) // TILE_SIZE, (my + self.oy) // TILE_SIZE
        # Fixed: Checking self.buildings
        if (gx, gy) in self.buildings:
            b_type = self.buildings[(gx, gy)].type
            costs = BUILDING_DEFINITIONS[b_type]["required_items"]
            for res, amount in costs.items():
                self.inventory.add_resource(res, amount)
            del self.buildings[(gx, gy)]
            return True
        return False

    def draw(self, screen, small_font, show_grid=False):
        # 1. Visual Grid
        self.map.draw(screen, self.ox, self.oy, small_font, show_grid=show_grid)

        # 2. FRUSTUM CULLING: Only draw buildings on screen
        view_rect = pygame.Rect(self.ox, self.oy, WIDTH, HEIGHT)
        # Fixed: Iterating self.buildings
        for b in self.buildings.values():
            if view_rect.colliderect(b.rect):
                b.draw(screen, self.ox, self.oy, small_font)

        # 3. Player
        self.player.draw_at_center(screen)

    def get_save_data(self):
        return {
            "player_pos": (self.player.rect.x, self.player.rect.y),
            "buildings": [
                {"gx": b.gx, "gy": b.gy, "type": b.type, "stored": b.stored_resources}
                for b in self.buildings.values()
            ]
        }

    def load_save_data(self, data):
        self.player.rect.topleft = data["player_pos"]
        self.buildings = {} # Fixed
        for b in data.get("buildings", []):
            self.buildings[(b["gx"], b["gy"])] = Building(b["gx"], b["gy"], b["type"], b["stored"])

    def update_vitals(self):
        # 1. Apply Decay
        self.player.stats["food"] = max(0, self.player.stats["food"] - DECAY_RATES["food"])
        self.player.stats["water"] = max(0, self.player.stats["water"] - DECAY_RATES["water"])

        # 2. Check for Starvation/Dehydration
        if self.player.stats["food"] <= 0 or self.player.stats["water"] <= 0:
            self.player.stats["hp"] = max(0, self.player.stats["hp"] - HEALTH_LOSS_RATE)