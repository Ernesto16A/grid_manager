# ui_hud.py
import pygame
import math
from data_settings import *
from ui_elements import draw_bar


def draw_vitals(ui, stats):
    tw, h1, h2, gap = 350, 12, 8, 4
    sx, sy = (WIDTH // 2) - (tw // 2), 20
    draw_bar(ui.screen, sx, sy, tw, h1, stats['hp'] / 100, VITAL_COLORS["hp"], VITAL_COLORS["bg"])
    sw = (tw - gap) // 2
    draw_bar(ui.screen, sx, sy + h1 + gap, sw, h2, stats['food'] / 100, VITAL_COLORS["food"], VITAL_COLORS["bg"])
    draw_bar(ui.screen, sx + sw + gap, sy + h1 + gap, sw, h2, stats['water'] / 100, VITAL_COLORS["water"],
             VITAL_COLORS["bg"])


def draw_build_ghost(ui, pos, ox, oy, inventory, selected, player_rect):
    gx, gy = math.floor((pos[0] + ox) / TILE_SIZE), math.floor((pos[1] + oy) / TILE_SIZE)
    sx, sy = gx * TILE_SIZE - ox, gy * TILE_SIZE - oy
    target = pygame.Rect(gx * TILE_SIZE, gy * TILE_SIZE, TILE_SIZE, TILE_SIZE)

    is_unlocked = selected in inventory.unlocked_blueprints
    has_stock = inventory.crafted_stock.get(selected, 0) > 0

    if ui.active_tab == "items":
        color = (255, 50, 50, 100)
    else:
        invalid = player_rect.colliderect(target) or not is_unlocked or not has_stock
        color = (255, 50, 50, 140) if invalid else (100, 255, 100, 140)

    s = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
    s.fill(color)
    ui.screen.blit(s, (sx, sy))
    pygame.draw.rect(ui.screen, COLORS["WHITE"], (sx, sy, TILE_SIZE, TILE_SIZE), 2)