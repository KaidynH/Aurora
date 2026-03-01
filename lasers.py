import pygame, random

class laser(pygame.sprite.Sprite):
    def __init__(self, px, py, psource):
        super().__init__()

         # Image initialize
        self.size = 30
        self.original_image = pygame.image.load("Images/laser.png")
        self.rect = self.original_image.get_rect()
        self.image = pygame.transform.rotozoom(self.original_image, -90, self.size/self.rect.width)
        self.rect = self.image.get_rect(center=(px, py))
        self.mask = pygame.mask.from_surface(self.image)

        # Laser comes from either alien or player
        self.source = psource

        # Position and movement variables
        self.speed = 15
        self.run = 0

    # General update function
    def update(self, screen):
        # Move bullet
        self.rect.x += self.run
        self.rect.y -= self.speed

        # Draw laser on screen
        screen.blit(self.image, self.rect)

        return super().update()