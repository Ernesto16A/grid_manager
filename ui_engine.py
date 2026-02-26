import pygame
from data_settings import *
from ui_elements import draw_button
import ui_menu_main, ui_menu_pause, ui_menu_gameover, ui_console, ui_hud


class UI:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont(FONT_NAME, FONT_SIZE_LARGE)
        self.small_font = pygame.font.SysFont(FONT_NAME, 20, bold=True)
        self.panel_width = SIDE_PANEL_WIDTH
        self.offset_x = self.panel_width
        self.active_tab = "buildings"
        self.save_msg_timer = 0
        self.btn_size = (320, 60)
        self.cx = WIDTH // 2 - self.btn_size[0] // 2
        self.rects = self._init_rects()

    def _init_rects(self):
        return {
            'menu': {
                "START": pygame.Rect(self.cx, HEIGHT // 2 - 130, *self.btn_size),
                "LOAD": pygame.Rect(self.cx, HEIGHT // 2 - 50, *self.btn_size),
                "SETTINGS": pygame.Rect(self.cx, HEIGHT // 2 + 30, *self.btn_size),
                "EXIT": pygame.Rect(self.cx, HEIGHT // 2 + 110, *self.btn_size)
            },
            'paused': {
                "CONTINUE": pygame.Rect(self.cx, HEIGHT // 2 - 160, *self.btn_size),
                "SETTINGS": pygame.Rect(self.cx, HEIGHT // 2 - 80, *self.btn_size),
                "SAVE": pygame.Rect(self.cx, HEIGHT // 2, *self.btn_size),
                "LOAD":     pygame.Rect(self.cx, HEIGHT // 2 + 80, *self.btn_size),
                "MENU": pygame.Rect(self.cx, HEIGHT // 2 + 160, *self.btn_size)
            },
            'settings': {
                "TOGGLE_FS": pygame.Rect(WIDTH // 2 + 120, HEIGHT // 2 - 20, 80, 40),
                "MENU": pygame.Rect(self.cx, HEIGHT - 100, *self.btn_size)
            },
            'game_over': {
                "NEW_GAME": pygame.Rect(self.cx, HEIGHT // 2 - 40, *self.btn_size),
                "LOAD":     pygame.Rect(self.cx, HEIGHT // 2 + 40, *self.btn_size),
                "MENU": pygame.Rect(self.cx, HEIGHT // 2 + 120, *self.btn_size)
            }
        }

    # --- DRAWING DELEGATION ---
    def draw_menu(self): ui_menu_main.draw_main_menu(self.screen, self)
    def draw_pause_menu(self): ui_menu_pause.draw_pause_menu(self.screen, self)
    def draw_game_over(self): ui_menu_gameover.draw_game_over_screen(self.screen, self)
    def draw_vitals(self, stats): ui_hud.draw_vitals(self, stats)
    def draw_build_ghost(self, *args): ui_hud.draw_build_ghost(self, *args)
    def draw_side_console(self, inv, is_open, sel): ui_console.draw_side_console(self, inv, is_open, sel)

    def draw_settings(self, is_fs):
        title = self.font.render("SETTINGS", True, COLORS["WHITE"])
        self.screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 80))
        r = self.rects['settings']['TOGGLE_FS']
        txt = self.font.render("FULLSCREEN", True, COLORS["WHITE"])
        self.screen.blit(txt, (r.left - txt.get_width() - 20, r.centery - txt.get_height() // 2))
        pygame.draw.rect(self.screen, COLORS["GREEN"] if is_fs else COLORS["GRAY"], r, border_radius=20)
        kx = r.right - 20 if is_fs else r.left + 20
        pygame.draw.circle(self.screen, COLORS["WHITE"], (kx, r.centery), 16)
        draw_button(self.screen, self.rects['settings']['MENU'], "BACK", self.font, COLORS["UI_BLUE"])

    # --- NOTIFICATIONS ---
    def trigger_save_message(self):
        self.save_msg_timer = 120

    def draw_notifications(self):
        if self.save_msg_timer <= 0: return
        alpha = min(255, self.save_msg_timer * 8)
        msg_surf = self.font.render("PROGRESS SAVED!", True, COLORS["WHITE"])
        msg_surf.set_alpha(alpha)
        msg_rect = msg_surf.get_rect(center=(WIDTH // 2, HEIGHT - 80))
        bg = pygame.Surface(msg_rect.inflate(40, 20).size, pygame.SRCALPHA)
        bg.fill((40, 40, 40, min(180, alpha)))
        self.screen.blit(bg, msg_rect.move(-20, -10))
        self.screen.blit(msg_surf, msg_rect)
        self.save_msg_timer -= 1

    # Safety catch for the crash
    def _draw_save_status(self):
        self.draw_notifications()

    # --- INPUT LOGIC ---
    def get_console_click(self, pos):
        px = WIDTH - self.panel_width + self.offset_x
        if pos[1] < 50:
            self.active_tab = "items" if pos[0] < px + (self.panel_width // 2) else "buildings"
            return "TAB_CHANGE"
        if self.active_tab == "buildings":
            idx = (pos[1] - 60) // 100
            if 0 <= idx < len(BUILD_MENU_ORDER): return BUILD_MENU_ORDER[int(idx)]
        return None

    def get_click_action(self, pos, state):
        for action, rect in self.rects.get(state, {}).items():
            if rect.collidepoint(pos): return action
        return None