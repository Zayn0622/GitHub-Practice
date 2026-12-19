import sys
import pygame

from ship import Ship

class AlienInvasion:
    """Overall class to manage game assets and behavior."""

    def __init__(self):
        """Initialize the game, and create game resources."""
        pygame.init()
        self.screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("Alien Invasion")

    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self._check_events()
            self._update_screen()

    def _check_events(self):
        """Respond to keypresses and mouse events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

    def _update_screen(self):
        """Update images on the screen, and flip to the new screen."""
        self.screen.fill((230, 230, 230))  # Fill the screen with a light gray color
        pygame.display.flip()  # Make the most recently drawn screen visible

        if __name__ == '__main__':
            # Make a game instance, and run the game.
            ai = AlienInvasion()
            ai.run_game()

    def __init__(self):
        """Initialize the game, and create game resources."""
        pygame.init()
        self.clock = pygame.time.Clock()
        #blnk
    def run_game(self):
        """Start the main loop for the game."""
        while True:
            self._check_events()
            self._update_screen()
            self.clock.tick(60)  # Limit the frame rate to 60 FPS
    def __init__(self):
        #blnk
        pygame.display.set_caption("Alien Invasion")

        self.bg_color = (230, 230, 230)  # Set the background color
    def run_game(self):
        #blnk
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

                self.screen.fill(self.bg_color)  # Fill the screen with the background color

                pygame.display.flip()  # Make the most recently drawn screen visible
                self.clock.tick(60)  # Limit the frame rate to 60 FPS
    #blnk
    import pygame
    from .settings import Settings
    class AlienInvasion:
        """Overall class to manage game assets and behavior."""

        def __init__(self):
            """Initialize the game, and create game resources."""
            pygame.init()
            self.settings = Settings()  # Create an instance of Settings
            self.screen = pygame.display.set_mode(
                (self.settings.screen_width, self.settings.screen_height)
            )
            pygame.display.set_caption("Alien Invasion")
        def run_game(self):
            #blnk
            self.screen.fill(self.settings.bg_color)  # Fill the screen with the background color
            pygame.display.flip()  # Make the most recently drawn screen visible
            self.clock.tick(60)  # Limit the frame rate to 60 FPS
        #blnk
        from settings import Settings
        from ship import Ship
        class AlienInvasion:
            """Overall class to manage game assets and behavior."""

            def __init__(self):
                #blnk
                pygame.display.set_caption("Alien Invasion")
                self.ship = Ship(self)  # Create an instance of Ship
            def run_game(self):
                #blnk
                self.screen.fill(self.settings.bg_color)  # Fill the screen with the background color
                self.ship.blitme()  # Draw the ship on the screen
                pygame.display.flip()  # Make the most recently drawn screen visible
                self.clock.tick(60)  # Limit the frame rate to 60 FPS
            def run_game(self):
                """Start the main loop for the game."""
                while True:
                    self._check_events()
            def _check_events(self):
                """Respond to keypresses and mouse events."""
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        sys.exit()
            def run_game(self):
                """Start the main loop for the game."""
                while True:
                    self._check_events()
                    self.clock.tick(60)  # Limit the frame rate to 60 FPS
            
                #blnk
                
            def _update_screen(self):
                """Update images on the screen, and flip to the new screen."""
                self.screen.fill(self.settings.bg_color)  # Fill the screen with the background color
                self.ship.blitme()  # Draw the ship on the screen
                pygame.display.flip() 

            def _check_events(self):
                """Respond to keypresses and mouse events."""
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        sys.exit()
                    elif event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_RIGHT:
                            self.ship.rect.x += 1  # Move the ship to the right