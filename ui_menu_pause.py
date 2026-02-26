import pygame
from data_settings import *
from ui_elements import draw_button


def draw_pause_menu(screen, ui_ref):
    """Draws the semi-transparent pause overlay with a list of menu buttons."""
    # 1. Darken Background
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 180))
    screen.blit(overlay, (0, 0))

    # 2. Title (Shifted up to accommodate 5 buttons)
    pause_surf = ui_ref.font.render("PAUSED", True, COLORS["WHITE"])
    screen.blit(pause_surf, pause_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 230)))

    # 3. Buttons (Iterates through 'paused' rects group)
    for action, rect in ui_ref.rects['paused'].items():
        # Highlight 'MENU' with a slightly different color or treat as default
        btn_color = (150, 50, 50) if action == "MENU" else COLORS["UI_BLUE"]

        draw_button(
            screen,
            rect,
            action.replace("_", " "),
            ui_ref.font,
            btn_color
        )