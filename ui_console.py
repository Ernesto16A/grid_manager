# ui_console.py
import pygame
from data_settings import *


def draw_side_console(ui, inv, is_open, selected):
    target = 0 if is_open else ui.panel_width
    ui.offset_x += (target - ui.offset_x) * UI_LAYOUT["SMOOTHING"]
    px = WIDTH - ui.panel_width + ui.offset_x

    if ui.offset_x < ui.panel_width:
        from ui_elements import draw_panel  # Import inside to avoid circularity
        draw_panel(ui.screen, px, 0, ui.panel_width, HEIGHT)

        # Tabs
        for i, name in enumerate(["items", "buildings"]):
            r = pygame.Rect(px + (i * (ui.panel_width // 2)), 0, ui.panel_width // 2, 50)
            c = UI_THEME["TAB_ACTIVE"] if ui.active_tab == name else UI_THEME["TAB_INACTIVE"]
            pygame.draw.rect(ui.screen, c, r)
            pygame.draw.rect(ui.screen, UI_THEME["TAB_BORDER"], r, 1)
            txt = ui.small_font.render(name.upper(), True, COLORS["WHITE"])
            ui.screen.blit(txt, txt.get_rect(center=r.center))

        if ui.active_tab == "items":
            _draw_resources(ui, px, inv.resources)
        else:
            _draw_blueprints(ui, px, inv, selected)


def _draw_resources(ui, px, resources):
    y = 70
    ui.screen.blit(ui.font.render("INVENTORY", True, COLORS["WHITE"]), (px + 20, y))
    for r_type, amt in resources.items():
        y += 45
        ui.screen.blit(ui.small_font.render(f"{r_type.upper()}:", True, (200, 200, 200)), (px + 30, y))
        ui.screen.blit(ui.small_font.render(str(amt), True, COLORS["GREEN"]), (px + ui.panel_width - 60, y))


def _draw_blueprints(ui, px, inv, selected):
    yellow = COLORS.get("YELLOW", (255, 255, 0))
    for i, b_type in enumerate(BUILD_MENU_ORDER):
        bp = BUILDING_DEFINITIONS[b_type]
        r = pygame.Rect(px + 10, 60 + (i * 100), ui.panel_width - 20, 90)
        is_unlocked = b_type in inv.unlocked_blueprints

        bg_color = UI_THEME["ROW_SELECTED"] if selected == b_type else UI_THEME["ROW_BG"]
        if not is_unlocked: bg_color = (35, 35, 40)

        pygame.draw.rect(ui.screen, bg_color, r, border_radius=UI_THEME["BORDER_RADIUS"])

        # Title
        t_txt = f"{bp['name']} ({inv.crafted_stock.get(b_type, 0)})" if is_unlocked else f"LOCKED: {bp['name']}"
        t_col = COLORS["WHITE"] if is_unlocked else (200, 60, 60)
        ui.screen.blit(ui.small_font.render(t_txt, True, t_col), (r.x + 10, r.y + 8))

        # Costs & Guide
        if is_unlocked:
            costs = [f"{inv.resources.get(res, 0)}/{req} {res[0].upper()}" for res, req in bp["required_items"].items()]
            label, can, guide = "Craft: " + ", ".join(costs), inv.can_afford_building(b_type), "L-Select | R-Craft"
        else:
            u_costs = bp.get("unlock_cost", {})
            fees = [f"{inv.resources.get(res, 0)}/{req} {res[0].upper()}" for res, req in u_costs.items()]
            label, can, guide = "Unlock: " + (", ".join(fees) if fees else "FREE"), inv.can_afford(
                u_costs), "L-Click to Unlock"

        ui.screen.blit(ui.small_font.render(label, True, (yellow if can else (150, 150, 150))), (r.x + 10, r.y + 36))
        ui.screen.blit(ui.small_font.render(guide, True, (120, 120, 120)), (r.x + 10, r.y + 62))