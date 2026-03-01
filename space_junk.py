import pygame, random

class junk(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        # All the possible options for junk
        self.junk_options = ["wrench"]
        self.junk_type = random.choice(self.junk_options)

        # junk disctionary - different space junk items have different attributes
        self.junk_dictionary = {"wrench":{"size":50, "fragile":False, "damage":5}, "screw":{}, "screwdriver":{}, "asteroid":{}, "satelite":{}}

        # Actual junk object in the form of a dictionary encompassing all of its components, used to initialize specific variables
        self.junk = self.junk_dictionary.get(self.junk_type)
        self.size = self.junk.get("size")
        self.fragile = self.junk.get("fragile")
        self.damage = self.junk.get("damage")

        # Image initialize
        self.original_image = pygame.image.load(f"Images/junk_images/{self.junk_type}.png")
        self.rect = self.original_image.get_rect()
        self.image = pygame.transform.rotozoom(self.original_image, random.randint(0,360), self.size/self.rect.width)
        self.rect = self.image.get_rect()
        self.mask = pygame.mask.from_surface(self.image)

        # Initialize speed variables changes below
        self.run = 0
        self.speed = random.randint(10, 20)
        run_max = int(self.speed*0.3)
        run_min = 3
    


        # Junk can spawn either on the left, top, or right border
        # The following chunk sets the spawn position and speed of the junk based on which spawn border is randomly chosen
        borders = ["left", "right", "top"]
        self.spawn = random.choice(borders)
        if self.spawn == "left":
            self.run = random.randint(run_min, run_max)
            self.rect.x = 0
            self.rect.y = random.randint(0, 200)
        elif self.spawn == "right":
            self.run = -random.randint(run_min, run_max)
            self.rect.x = 600-self.size
            self.rect.y = random.randint(0,200)
        else:
            self.run = random.randint(-run_max, run_max)
            self.rect.x = random.randint(0, 600-self.size)
            self.rect.y = 0
            

    # General update function
    def update(self, screen):
        # Move junk
        self.rect.x += self.run
        self.rect.y += self.speed

        # Draw junk on screen
        screen.blit(self.image, self.rect)

        return super().update()