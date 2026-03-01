import pygame

class ship(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        # Image initialize
        self.size = 125
        self.original_image = pygame.image.load("Images/ship.png")
        self.rect = self.original_image.get_rect()
        self.image = pygame.transform.smoothscale_by(self.original_image, self.size/self.rect.width)
        self.rect = self.image.get_rect(center=self.rect.center)
        self.mask = pygame.mask.from_surface(self.image)

        # Position and movement variables
        self.rect.centerx = 300
        self.rect.y = 1200 - self.size - 10
        self.speed = 10

        # Shooting cooldown timer
        self.cooldown_timer = 0
        self.cooldown_length = 10

        # Player health starts at 100 and slowly goes down as it gets hit by space junk
        # When player health hits zero, the game ends
        self.health = 100

        # Score
        self.score = 0

        # Stars collected will act as a multiplier
        self.stars_collected = 0
    
    
    # Move left or right
    def move(self, direction):
        speed = self.speed
        if direction == "l" and self.rect.x > 0:
            self.rect.centerx -= speed
        elif direction == "r" and self.rect.x < 600-self.size:
            self.rect.centerx += speed

    # Player handling shooting
    def shoot(self):
        # Shoot if done cooling and begin cool dowm
        if self.cooldown_timer <= 0:
            self.cooldown_timer = self.cooldown_length
            return True
        # Don't shoot if still cooling down
        return False
    
    # Damage ship when hit with space junk
    def damage(self, damage):
        self.health -= damage
    
    # Collect stars when colliding with them
    def collect_stars(self, stars):
        self.stars_collected += len(stars)



    # General update function
    def update(self, screen):
        # Draw health bar
        # Black rectangle under a colored rectangle that gets smaller and turns from green to red as the health goes down
        pygame.draw.rect(screen, (0, 0, 0), (10, 1145, 110, 35))
        pygame.draw.rect(screen, ((100-self.health)*2.55,self.health*2.55, 0), (15, 1150, self.health, 25))

        # Draw image to screen
        screen.blit(self.image, self.rect)


        # Move down cooldown timer
        if self.cooldown_timer > 0:
            self.cooldown_timer -= 1
