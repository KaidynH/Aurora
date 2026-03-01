import pygame, random
from background import space_background
from rocket import ship
from lasers import laser
from space_junk import junk
from stars import star


# Pygame setup
WIDTH = 600
HEIGHT = 800
pygame.init()
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
SCREEN.fill((150, 0, 200))
clock = pygame.time.Clock()
FPS = 30


# Background
background = pygame.sprite.Group(space_background(0), space_background(-HEIGHT*2))

# Player's ship
player = ship()

# Sprite groups
players_lasers = pygame.sprite.Group()
alien_lasers = pygame.sprite.Group()
stars = pygame.sprite.Group()
space_junk = pygame.sprite.Group(junk())
# Group of every sprite on the screen
all_sprites = pygame.sprite.Group(*background.sprites(), *space_junk.sprites(), player)

# Spawn rates go from 0 - 200
junk_spawn_rate = 4
alien_spawn_rate = 2
stars_spawn_rate = 2

# Game runner
run = True
while run:
    # Wait between frames
    clock.tick(FPS)

    # Handle events
    for event in pygame.event.get():
        # Close the game
        if event.type == pygame.QUIT:
            run = False
        
        # Single press key actions
        elif event.type == pygame.KEYDOWN:
            # Space bar - Shoot a bullet from the tip of the ship
            if event.key == pygame.K_SPACE:
                new_laser = laser(player.rect.centerx, player.rect.y+5, "player")
                if player.shoot():
                    players_lasers.add(new_laser)
                    all_sprites.add(new_laser)
                
    # Long press key actions
    keys = pygame.key.get_pressed()
    # Move ship left or right
    if keys[pygame.K_a or pygame.K_LEFT]:
        player.move("l")
    if keys[pygame.K_d or pygame.K_RIGHT]:
        player.move("r")

    # Add junk according to spawn rate
    spawn_num = random.randint(0, 200)
    if spawn_num <= junk_spawn_rate:
        new_junk = junk()
        space_junk.add(new_junk)
        all_sprites.add(new_junk)
    if spawn_num <= stars_spawn_rate:
        new_star = star()
        stars.add(new_star)
        all_sprites.add(new_star)

    # Check collision
    # Space junk - player collision :(
    junk_hit = pygame.sprite.spritecollide(player, space_junk, False, pygame.sprite.collide_mask)
    if junk_hit:
        all_sprites.remove(*junk_hit)
        space_junk.remove(*junk_hit)
        player.damage(sum(hit.damage for hit in junk_hit))
    # Star - colision :)
    stars_hit = pygame.sprite.spritecollide(player, stars, False, pygame.sprite.collide_mask)
    if stars_hit:
        all_sprites.remove(*stars_hit)
        stars.remove(*stars_hit)
        player.collect_stars(stars_hit)
    # Player laser - space junk collision :)

    # Alien laser - player collision :(
    
    # Update sprites
    all_sprites.update(SCREEN)

    # End the game when player health hits zero
    if player.health <= 0:
        run = False

    pygame.display.update()

    

