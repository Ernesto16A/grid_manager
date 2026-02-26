import pygame
from data_settings import TILE_SIZE

class Item:
    def __init__(self, x, y, size, color, item_type="crystal"):
        # Position in the actual world (can be placed on grid or relative to buildings)
        self.rect = pygame.Rect(x, y, size, size)
        self.color = color
        self.item_type = item_type
        self.collected = False

    def check_collision(self, player_rect):
        """Checks if the player's world-rect overlaps the item's world-rect."""
        if not self.collected and self.rect.colliderect(player_rect):
            self.collected = True
            return True
        return False

    def draw(self, screen, offset_x, offset_y):
        """Draw the item relative to the camera."""
        if not self.collected:
            # Shift coordinate by camera offset
            screen_x = self.rect.centerx - offset_x
            screen_y = self.rect.centery - offset_y

            # Only draw if within screen bounds (Culling)
            scr_w, scr_h = screen.get_size()
            if -50 < screen_x < scr_w + 50 and -50 < screen_y < scr_h + 50:
                # We'll draw resource items as diamonds/polygons for a better look
                points = [
                    (screen_x, screen_y - self.rect.width // 2), # Top
                    (screen_x + self.rect.width // 2, screen_y), # Right
                    (screen_x, screen_y + self.rect.width // 2), # Bottom
                    (screen_x - self.rect.width // 2, screen_y)  # Left
                ]
                pygame.draw.polygon(screen, self.color, points)
                # Small white highlight
                pygame.draw.circle(screen, (255, 255, 255), (screen_x - 3, screen_y - 3), 2)