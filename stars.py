import pygame, random

class star(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        # Image initialize
        self.size = 50
        self.original_image = pygame.image.load("Images/star.png")
        self.rect = self.original_image.get_rect()
        self.image = pygame.transform.smoothscale_by(self.original_image, self.size/self.rect.width)
        self.rect = self.image.get_rect(center=self.rect.center)

        # Position and movement variables
        self.rect.x = random.randint(0, 600-self.size)
        self.rect.y = random.randint(-100, -self.size)
        self.speed = 15


    # General update function
    def update(self, screen):
        # Move star down the screen
        self.rect.y += self.speed
        # Draw the Image
        screen.blit(self.image, self.rect)

        return super().update()