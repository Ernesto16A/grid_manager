import pygame
from data_settings import *


def draw_bar(surface, x, y, w, h, ratio, color, bg_color):
    """Draws a framed status bar."""
    rect = pygame.Rect(x, y, w, h)
    pygame.draw.rect(surface, bg_color, rect)
    if ratio > 0:
        pygame.draw.rect(surface, color, (x, y, int(w * ratio), h))
    pygame.draw.rect(surface, (0, 0, 0), rect, 1)


def draw_panel(surface, x, y, w, h):
    """Draws a standard UI panel background."""
    pygame.draw.rect(surface, UI_THEME["PANEL_BG"], (x, y, w, h))
    pygame.draw.line(surface, UI_THEME["PANEL_BORDER"], (x, y), (x, y + h), 2)


def draw_button(surface, rect, text, font, color, is_exit=False):
    """Draws a stylized button."""
    btn_color = COLORS["RED"] if is_exit else color
    pygame.draw.rect(surface, btn_color, rect, border_radius=UI_THEME["BORDER_RADIUS"])
    # Outline for the button
    pygame.draw.rect(surface, COLORS["WHITE"], rect, 2, border_radius=UI_THEME["BORDER_RADIUS"])

    txt_surf = font.render(text, True, COLORS["WHITE"])
    surface.blit(txt_surf, txt_surf.get_rect(center=rect.center))