import pygame
from data_settings import *
from ui_engine import UI
from core_data import save_to_file, load_from_file, get_new_session
from core_input import handle_game_events, handle_mouse_clicks


class GameEngine:
    def __init__(self):
        pygame.init()
        self.fullscreen = FULLSCREEN
        self._init_screen()
        self.clock, self.running = pygame.time.Clock(), True
        self.state, self.previous_state = 'menu', 'menu'

        # Managers
        self.inventory, self.world = get_new_session()
        self.ui = UI(self.screen)
        self.show_inventory = False
        self.selected_building_type = BUILD_MENU_ORDER[0]

    def _init_screen(self):
        flags = pygame.SCALED | (pygame.FULLSCREEN if self.fullscreen else 0)
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT), flags)
        pygame.display.set_caption(TITLE)

    def handle_ui_action(self, action):
        """Processes high-level commands from UI buttons or hotkeys."""
        if action == "START":
            self.inventory, self.world = get_new_session()
            self.state = 'playing'
            self.show_inventory = False

        elif action == "CONTINUE":
            self.state = 'playing'

        elif action == "SAVE":
            save_to_file(self.inventory, self.world, self.ui)

        elif action == "LOAD":
            if load_from_file(self.inventory, self.world):
                self.state = 'playing'
                self.show_inventory = False

        elif action == "SETTINGS":
            self.previous_state, self.state = self.state, 'settings'

        elif action == "TOGGLE_FS":
            self.fullscreen = not self.fullscreen
            self._init_screen()
            self.ui.__init__(self.screen)

        elif action == "MENU":
            self.state = 'menu'

        elif action == "NEW_GAME":
            self.inventory, self.world = get_new_session()
            self.state = 'playing'
            self.show_inventory = False

        elif action == "BACK_LOGIC":
            states = {'settings': self.previous_state, 'playing': 'paused', 'paused': 'playing'}
            self.state = states.get(self.state, self.state)

        elif action == "EXIT":
            self.running = False

    def update(self):
        # We only update the world and allow building if we are in 'playing' state
        if self.state == 'playing':
            self.world.update(pygame.key.get_pressed())

            # Check for Death
            if self.world.player.stats["hp"] <= 0:
                self.state = 'game_over'

            # Continuous mouse handling (Placement/Demolition)
            if self.show_inventory and pygame.mouse.get_pressed()[0]:
                mx, my = pygame.mouse.get_pos()
                px = WIDTH - self.ui.panel_width + self.ui.offset_x
                if mx < px:
                    if self.ui.active_tab == "buildings":
                        self.world.request_placement(mx, my, self.selected_building_type)
                    else:
                        self.world.request_demolish(mx, my)

    def draw(self):
        # Fill background based on state
        self.screen.fill(COLORS["BACKGROUND"] if self.state in ['menu', 'settings'] else COLORS["GRASS"])

        if self.state == 'menu':
            self.ui.draw_menu()
        elif self.state == 'settings':
            self.ui.draw_settings(self.fullscreen)
        else:
            # 1. Background Game World (Drawn for Playing, Paused, and Game Over)
            self.world.draw(self.screen, self.ui.small_font,
                            (self.show_inventory and self.ui.active_tab == "buildings"))

            # 2. UI Overlays (HUD)
            self.ui.draw_vitals(self.world.player.stats)
            self.ui.draw_side_console(self.inventory, self.show_inventory, self.selected_building_type)

            # 3. Build Ghost (Only if alive and actively playing)
            if self.state == 'playing' and self.show_inventory and self.ui.active_tab == "buildings":
                mx, my = pygame.mouse.get_pos()
                px = WIDTH - self.ui.panel_width + self.ui.offset_x
                if mx < px:
                    self.ui.draw_build_ghost((mx, my), self.world.ox, self.world.oy,
                                             self.inventory, self.selected_building_type, self.world.player.rect)

            # 4. State-Specific Menus
            if self.state == 'paused':
                self.ui.draw_pause_menu()
            elif self.state == 'game_over':
                self.ui.draw_game_over()

        # 5. Global Notifications (Save messages, etc)
        self.ui._draw_save_status()
        pygame.display.flip()

    def run(self):
        while self.running:
            self.clock.tick(FPS)
            for event in pygame.event.get():
                handle_game_events(event, self)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    handle_mouse_clicks(event.pos, event.button, self)
            self.update()
            self.draw()
        pygame.quit()