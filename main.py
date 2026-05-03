# Write a program to create a Space Invader Game using Pygame Library in Python.
import pygame
import random
pygame.init()
WIDTH,HEIGHT = 800,600
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame .display.set_caption("space invaders game")
icon = pygame.image.load("ufo1.png")
pygame.display.set_icon(icon)
clock = pygame.time.clock()
background = pygame.image.load("background.jpg")
background = pygame.transform.scale(background(WIDTH,HEIGHT))

player_img = pygame.image.load("player.png")
player_img = pygame.transform.scale(player_img(70,70))

enemy_img = pygame.image.load("enemy.png")
enemy_img = pygame.transform.scale(enemy_img(40,60))

bullet_img = pygame.image.load("bullet.png")
bullet_img = pygame.transform.scale(bullet_img(20,15))

player_x = WIDTH//2-30
player_y = HEIGHT-60
player_speed = 6

bullet_x = 0
bullet_y = player_y
bullet_speed = 8
bullet_state = "ready"

num_enemies = 6
enemy_x = []
enemy_y = []
enemy_dx = []
for i in range(num_enemies):
    enemy_x.append(random.randint(50,WIDTH-60))
    enemy_x.append(random.randint(30,130))
    enemy_dx.append(3)
score = 0
font = pygame.font.SysFont(None,36)
game_over = pygame.font.SysFont(None,42)
def show_score():
    text = font.render(f"score : {score}",True,(255,255,255))
    screen.blit(text,(10,10))
def game_over():
    text = font.render("Game over!!!",True,(255,0,0))
    screen.blit(text,(250,200))
def fire_bullet(x,y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bullet_img,(x+25,y))