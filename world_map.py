import pygame
from data_settings import COLORS, TILE_SIZE, WIDTH, HEIGHT


class Map:
    def __init__(self):
        # We no longer need world_size; the universe is now a dictionary.
        # The buildings dictionary is managed by WorldManager, not here.
        pass

    def draw(self, screen, offset_x, offset_y, font, show_grid=False):
        """Draws the infinite scrolling background grid."""

        # 1. Background Fill (Ensures the 'void' has color)
        # screen.fill(COLORS["GRASS"]) # Usually handled in core_engine.py for performance

        # 2. Infinite Virtual Grid
        if show_grid:
            # Modulo math creates the 'treadmill' effect for the grid
            start_x = -(offset_x % TILE_SIZE)
            start_y = -(offset_y % TILE_SIZE)

            # Draw Vertical Lines (from start_x to screen width)
            for x in range(int(start_x), WIDTH + TILE_SIZE, TILE_SIZE):
                pygame.draw.line(screen, COLORS["GRID"], (x, 0), (x, HEIGHT), 1)

            # Draw Horizontal Lines (from start_y to screen height)
            for y in range(int(start_y), HEIGHT + TILE_SIZE, TILE_SIZE):
                pygame.draw.line(screen, COLORS["GRID"], (0, y), (WIDTH, y), 1)

        # 3. Origin Marker (Optional: Helps the player find (0,0) in an infinite world)
        # if abs(offset_x) < WIDTH and abs(offset_y) < HEIGHT:
        #    pygame.draw.circle(screen, COLORS["WHITE"], (-offset_x, -offset_y), 5)