import pygame
from core_engine import GameEngine

import ctypes
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass # Non-windows systems don't need this

def main():
    game = GameEngine()
    try:
        game.run()
    except Exception as e:
        print(f"Game crashed! Error: {e}")
    finally:
        pygame.quit() # This restores your monitors even if the game breaks!

if __name__ == "__main__":
    main()