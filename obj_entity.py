import pygame
from data_settings import WIDTH, HEIGHT, TILE_SIZE, COLORS, BUILDING_DEFINITIONS


class Entity:
    def __init__(self, x, y, size, color):
        # We use a float-based rect for smoother movement math
        self.rect = pygame.Rect(x, y, size, size)
        self.color = color

    def move(self, dx, dy):
        self.rect.x += dx
        self.rect.y += dy

    def draw_at_center(self, screen):
        """Draws the player as a circle exactly in the screen center."""
        center = (WIDTH // 2, HEIGHT // 2)
        radius = self.rect.width // 2
        pygame.draw.circle(screen, self.color, center, radius)
        # Highlight for orientation
        pygame.draw.circle(screen, COLORS["WHITE"], (center[0] - 5, center[1] - 5), 4)


class Building:
    def __init__(self, gx, gy, b_type, initial_resources=0):
        self.gx, self.gy = gx, gy
        self.type = b_type
        # Position is snapped to the infinite grid
        self.rect = pygame.Rect(gx * TILE_SIZE, gy * TILE_SIZE, TILE_SIZE, TILE_SIZE)

        # Pull all data from data_settings.py (Declarative)
        blueprint = BUILDING_DEFINITIONS[b_type]
        self.production_type = blueprint["produced_item"]
        self.max_storage = blueprint["max_storage"]
        self.spawn_speed = blueprint["spawn_speed"]
        self.color = blueprint["color"]

        self.stored_resources = initial_resources
        self.last_production_time = pygame.time.get_ticks()

    def update(self):
        """Produces resources into internal storage."""
        now = pygame.time.get_ticks()
        if now - self.last_production_time >= self.spawn_speed:
            if self.stored_resources < self.max_storage:
                self.stored_resources += 1
            self.last_production_time = now

    def draw(self, screen, ox, oy, font):
        """Draws building with efficient screen-space translation."""
        # Calculate screen position once
        dx, dy = self.rect.x - ox, self.rect.y - oy

        # Draw main block
        pygame.draw.rect(screen, self.color, (dx, dy, TILE_SIZE, TILE_SIZE))
        pygame.draw.rect(screen, COLORS["WHITE"], (dx, dy, TILE_SIZE, TILE_SIZE), 2)

        if self.stored_resources > 0:
            text_str = str(self.stored_resources)
            is_full = self.stored_resources >= self.max_storage
            # Use COLORS from settings
            text_color = COLORS["GREEN"] if is_full else COLORS["WHITE"]

            text_surf = font.render(text_str, True, text_color)
            # Center math: (TileSize // 2) - (TextSize // 2)
            tr = text_surf.get_rect(center=(dx + TILE_SIZE // 2, dy + TILE_SIZE // 2))

            # Draw simple text (Shadows are expensive in high-count infinite maps)
            screen.blit(text_surf, tr)

class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, PLAYER_SIZE, PLAYER_SIZE)
        self.stats = {} # Will be filled by the Engine