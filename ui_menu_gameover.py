import pygame
from data_settings import *
from ui_elements import draw_button


def draw_game_over_screen(screen, ui_ref):
    """Draws the dark red death overlay and handles the 'Game Over' menu buttons."""

    # 1. Background Overlay (Red tint for impact)
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((80, 0, 0, 180))
    screen.blit(overlay, (0, 0))

    # 2. Death Title
    death_font = pygame.font.SysFont(FONT_NAME, 90, bold=True)
    title_surf = death_font.render("YOU DIED", True, (255, 50, 50))
    # Positioned high enough to clear the 3 buttons below
    screen.blit(title_surf, title_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 160)))

    # 3. Dynamic Button Rendering
    # Iterates through the 'game_over' group: NEW_GAME, LOAD, MENU
    for action, rect in ui_ref.rects['game_over'].items():
        # Logic: Red for New Game, Blue for everything else
        btn_color = (180, 40, 40) if action == "NEW_GAME" else COLORS["UI_BLUE"]

        # Draw the button with formatted text (e.g., "NEW_GAME" -> "NEW GAME")
        draw_button(
            screen,
            rect,
            action.replace("_", " "),
            ui_ref.font,
            btn_color
        )