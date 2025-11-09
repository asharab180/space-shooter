import math
import random
import pygame


# Constants for game parameters
PLAYER_START_Y = 380
ENEMY_START_Y_MIN = 50
ENEMY_START_Y_MAX = 150
ENEMY_SPEED_X = 4
ENEMY_SPEED_Y = 20
BULLET_SPEED_Y = 30
COLLISION_DISTANCE = 27

# Initialize Pygame
import pygame
pygame.init()

# Create the screen
# Assuming SCREEN_WIDTH and SCREEN_HEIGHT are defined elsewhere or need to be defined.
# For this snippet, I'll assume they are defined as common game screen sizes.
SCREEN_WIDTH = 800  # Example value, adjust as needed
SCREEN_HEIGHT = 600 # Example value, adjust as needed
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Background
background = pygame.image.load('background.png')

# Caption and Icon
pygame.display.set_caption("Space Invader")
icon = pygame.image.load('ufo.png')
pygame.display.set_icon(icon)

import pygame
import random # Required for random enemy positioning

# Constants for game parameters
PLAYER_START_Y = 380
ENEMY_START_Y_MIN = 50
ENEMY_START_Y_MAX = 150
ENEMY_SPEED_X = 4
ENEMY_SPEED_Y = 20
BULLET_SPEED_Y = 30
COLLISION_DISTANCE = 27

# Screen dimensions (assuming common values, adjust as needed)
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Initialize Pygame
pygame.init()

# Create the screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Background
background = pygame.image.load('background.png')

# Caption and Icon
pygame.display.set_caption("Space Invader")
icon = pygame.image.load('ufo.png')
pygame.display.set_icon(icon)

# Enemy
enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemies = 6 # Number of enemies to create

for i in range(num_of_enemies):
    enemyImg.append(pygame.image.load('enemy.png'))
    # Random X position for enemy, ensuring it stays within screen bounds (SCREEN_WIDTH - enemy_width)
    # Assuming enemy_width is 64 based on the comment in the image
    enemyX.append(random.randint(0, SCREEN_WIDTH - 64))
    # Random Y position for enemy within the defined range
    enemyY.append(random.randint(ENEMY_START_Y_MIN, ENEMY_START_Y_MAX))
    enemyX_change.append(ENEMY_SPEED_X)
    enemyY_change.append(ENEMY_SPEED_Y)

# Bullet
bulletImg = pygame.image.load('bullet.png')
bulletX = 0
bulletY = PLAYER_START_Y # Bullet starts at the player's Y position
bulletX_change = 0 # Bullet only moves vertically
bulletY_change = BULLET_SPEED_Y







