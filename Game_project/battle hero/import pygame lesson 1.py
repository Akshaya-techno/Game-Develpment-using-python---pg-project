import pygame
import random

import math
from pygame import mixer

#initialize the pygame
pygame.init()

#screen creation
screen=pygame.display.set_mode((800,600))

#background creation
background=pygame.image.load('battle hero/bg.png')

# Sound
mixer.music.load("battle hero/background.wav")
mixer.music.play(-1)

#caption and icon
pygame.display.set_caption("Thalaivar Swag")
icon=pygame.image.load('battle hero/handgun(1).png')
pygame.display.set_icon(icon)

#player
playerImg=pygame.image.load('battle hero/shooting-range.png')
playerX=100
playerY=250
playerY_change=0

#enemy
enemyImg = []
enemyX = []
enemyY = []
enemyX_change = []
enemyY_change = []
num_of_enemies = 3

for i in range(num_of_enemies):
    enemyImg.append(pygame.image.load('battle hero/rocksteady.png'))
    enemyY.append(random.randint(0, 536))
    enemyX.append(random.randint(650, 750))
    enemyX_change.append(-40)
    enemyY_change.append(1)

#Bullet
    
#Ready- can't see the bullet on the screen
# Fire - The bullet is currently moving
    
bulletImg=pygame.image.load('battle hero/bullet.png')
bulletX=100
bulletY=0
bulletX_change=10
bulletY_change=250
bullet_state="ready"

#Score

score_value = 0
font = pygame.font.Font('freesansbold.ttf', 32)

textX = 10
testY = 10

# Game Over
over_font = pygame.font.Font('freesansbold.ttf', 64)


def show_score(x, y):
    score = font.render("Score : " + str(score_value), True, (255, 255, 255))
    screen.blit(score, (x, y))


def game_over_text():
    over_text = over_font.render("GAME OVER", True, (255, 255, 255))
    screen.blit(over_text, (200, 250))


def player(x,y):
    screen.blit(playerImg,(x,y))


def enemy(x,y,i):
    screen.blit(enemyImg[i],(x,y))


def fire_bullet(x, y):
    global bullet_state
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 10, y + 10))

def isCollision(enemyX, enemyY, bulletX, bulletY):
    distance = math.sqrt(math.pow(enemyY - bulletY, 2) + (math.pow(enemyX - bulletX, 2)))
    if distance < 27:
        return True
    else:
        return False


#game loop
running= True
while running:
    #RGB
    screen.fill((0,0,0))
    screen.blit(background,(0,0))
    
    

    for event in pygame.event.get():

        if event.type==pygame.QUIT:
            running=False

        #key function
        if event.type == pygame.KEYDOWN:
           
            if event.key==pygame.K_UP:
                playerY_change=-1
            if event.key==pygame.K_DOWN:
                playerY_change=1
            if event.key==pygame.K_SPACE:
                if bullet_state is "ready":
                    bulletSound = mixer.Sound("battle hero/laser.wav")
                    bulletSound.play()
                    # Get the current y cordinate of the spaceship
                    bulletY = playerY
                    fire_bullet(bulletX, bulletY)



        if event.type==pygame.KEYUP:
            
            if event.key==pygame.K_UP or event.key==pygame.K_DOWN:
                playerY_change=0
        
    
    
    #thalaivar boundry set
    playerY+=playerY_change
    if playerY<=0:
        playerY=0
    elif playerY>=536:
        playerY=536


    #enemy movement
    game_over=False
    for i in range(num_of_enemies):

        # Game Over
        if enemyX[i] <=150:
            for j in range(num_of_enemies):
                enemyX[j] = 2000
            game_over_text()
            break
        
        
        enemyY[i]+=enemyY_change[i]

        if enemyY[i]<=0:
            enemyY_change[i]=1
            enemyX[i]+=enemyX_change[i]
        elif enemyY[i]>=536:
            enemyY_change[i]=-1
            enemyX[i]+=enemyX_change[i]

        # Collision
        collision = isCollision(enemyX[i], enemyY[i], bulletX, bulletY)
        if collision:
            explosionSound = mixer.Sound("battle hero/explosion.wav")
            explosionSound.play()
            bulletX = 100
            bullet_state = "ready"
            score_value += 1
            enemyX[i] = random.randint(650, 750)
            enemyY[i] = random.randint(0, 536)
        
        enemy(enemyX[i], enemyY[i], i)
    
     # Bullet Movement
    if bulletX >=736:
        bulletX = 150
        bullet_state ="ready"
    
    if bullet_state is "fire":
        fire_bullet(bulletX, bulletY)
        bulletX += bulletX_change
        
    


    player(playerX,playerY)
    show_score(testY,textX)
   
    pygame.display.update()