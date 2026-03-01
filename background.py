import pygame

"""

There are two background images that are constantly moving down to simulate the ship flying up
When one image moves off the bottom of the screen, it is placed ontop of the image over it
This creates a forever scrolling background using a repeated image

"""

class space_background(pygame.sprite.Sprite):
    def __init__(self, py):
        super().__init__()

        # Image initialize
        self.size = 2400
        self.original_image = pygame.image.load("Images/space.jpg")
        self.rect = self.original_image.get_rect()
        self.image = pygame.transform.rotozoom(self.original_image, 90, self.size/self.rect.width)
        self.rect = self.image.get_rect(center=self.rect.center)

        # Position and movement variables
        self.rect.x = 0
        self.rect.y = py
        self.speed = 15


    # General update function
    def update(self, screen):
        # Scroll down
        self.rect.y += self.speed

        # Move background image on top of one above it when it mvoes off the bottom of the screen
        if self.rect.y > 1200:
            self.rect.y -= self.size * 1.5

        # Draw the background
        screen.blit(self.image, self.rect)

        return super().update()