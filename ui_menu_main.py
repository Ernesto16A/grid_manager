import pygame
from data_settings import *
from ui_elements import draw_button


def draw_main_menu(screen, ui_ref):
    """Draws the primary title screen."""
    # 1. Title
    title_font = pygame.font.SysFont(FONT_NAME, 70, bold=True)
    title_surf = title_font.render(TITLE, True, COLORS["PLAYER"])
    screen.blit(title_surf, title_surf.get_rect(center=(WIDTH // 2, 100)))

    # 2. Buttons
    for action, rect in ui_ref.rects['menu'].items():
        draw_button(screen, rect, action.replace("_", " "), ui_ref.font, COLORS["UI_BLUE"], action == "EXIT")

    # 3. Save status overlay
    ui_ref._draw_save_status()