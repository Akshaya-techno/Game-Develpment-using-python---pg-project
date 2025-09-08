import pygame
import sys
import random
import math
from pygame import mixer


#Initialize Pygame
pygame.init()

# Set up the screen
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Game Selection Menu")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN=(0, 255, 0)

# Fonts
font = pygame.font.Font(None, 36)

# Game options
game_options = ["Battle Field", "Wheel Of Time", "Exit"]
selected_option = 0

def game1():      
    pygame.init()
    screen=pygame.display.set_mode((800,600))

    #background creation
    background=pygame.image.load(r'Game_project\battle hero\bg.png')

    # Sound
    mixer.music.load(r"Game_project\battle hero\background.wav")
    mixer.music.play(-1)

    #caption and icon
    pygame.display.set_caption("Thalaivar Swag")
    icon=pygame.image.load(r'Game_project\battle hero\handgun(1).png')
    pygame.display.set_icon(icon)

    #player
    playerImg=pygame.image.load(r'Game_project\battle hero\shooting-range.png')
    playerX=100
    playerY=250
    playerY_change=0

    #enemy
    enemyImg = []
    enemyX = []
    enemyY = []
    enemyX_change = []
    enemyY_change = []
    num_of_enemies = 10

    for i in range(num_of_enemies):
        enemyImg.append(pygame.image.load(r'Game_project\battle hero\rocksteady.png'))
        enemyY.append(random.randint(0, 536))
        enemyX.append(random.randint(650, 750))
        enemyX_change.append(-40)
        enemyY_change.append(5)

    #Bullet
    
    #Ready- can't see the bullet on the screen
    # Fire - The bullet is currently moving
    
    bulletImg=pygame.image.load(r'Game_project/battle hero/bullet.png')
    bulletX=100
    bulletY=250
    bulletX_change=10
    #bulletY_change=10
    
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
       
        screen.blit(bulletImg, (x + 1, y + 10))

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
                mixer.music.stop()            
            #key function
            if event.type == pygame.KEYDOWN:
           
                if event.key==pygame.K_UP:
                    playerY_change=-1
                if event.key==pygame.K_DOWN:
                    playerY_change=1
                if event.key==pygame.K_SPACE:
                    if bullet_state is "ready":
                        bullet_state = "fire"
                        bulletSound = mixer.Sound(r"Game_project\battle hero\laser.wav")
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


        
        for i in range(num_of_enemies):

                # Game Over
            if enemyX[i] <=160:
                for j in range(num_of_enemies):
                    enemyX[j] = 1000
                    game_over_text();                                                                                                                                                                                                                                        
                    break
                break
            
            #enemy movement
        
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
                explosionSound = mixer.Sound(r"Game_project\battle hero\explosion.wav")
                explosionSound.play()
                bulletX = 150
                bullet_state = "ready"
                score_value += 1
                enemyX[i] = random.randint(650, 750)
                enemyY[i] = random.randint(0, 536)
            
            enemy(enemyX[i], enemyY[i], i)
        
        # Bullet Movement
        if bullet_state is "fire":
            fire_bullet(bulletX, bulletY)
            bulletX += bulletX_change

        # Reset bullet position when it goes off the screen
        if bulletX >= 800:
            bulletX = 100
            bulletY = playerY
            bullet_state = "ready"
            
        

        player(playerX,playerY)
        show_score(testY,textX)
        pygame.display.update()
        
    

# Game 2 Function
def game2():
    pygame.init()

    KEY_UP = 273
    KEY_DOWN = 274
    KEY_RIGHT = 275
    KEY_LEFT = 276
    KEY_A = 97
    KEY_Q = 113
    KEY_S = 115
    
    
    
    def intro():
        pygame.init() 
        
    
         
             
        pygame.mixer.init()
        pygame.mixer.music.load(r'Game_project\Wheel_Of_Time\wheel_of_time_introSong.ogg')
        pygame.mixer.music.play(-1)
        width = 500        
        height = 500
      
        screen = pygame.display.set_mode((width, height))
        background_image = pygame.image.load(r'Game_project\Wheel_Of_Time\images\intro_bg.png').convert_alpha()
        pygame.display.set_caption('Wheel Of Time')
        clock = pygame.time.Clock()
    
     
        intro_message = "Press \'s\' to start the Game"
    
    
     
        stop_game = False
        while not stop_game:
            
            for event in pygame.event.get():
               
                if event.type == pygame.KEYDOWN:
                   if event.key == KEY_S:
                        snow_dead()
                        
                        stop_game = True  
                         
                    
                if event.type == pygame.QUIT:
                    stop_game = True
    
    
            
            screen.blit(background_image,(0,0)) 
            font = pygame.font.Font(r'Game_project\Wheel_Of_Time\ProtestRevolution-Regular.ttf', 25)   
            intro_text = font.render(intro_message, True, (228, 228, 228))
            screen.blit(intro_text, (100, 440))     
    
    
       
    
            pygame.display.update()
            clock.tick(60)
        pygame.mixer.music.stop() 
        pygame.quit()
        
    
    
    
    
    def thumbs_up():
        pygame.init()
        width = 500
        height = 500
    
        
    
      
        pygame.mixer.init()
        pygame.mixer.music.load(r'Game_project\Wheel_Of_Time\thumbs_up.ogg')
        sound = pygame.mixer.Sound(r'Game_project\Wheel_Of_Time\thumbs_up.ogg')
        pygame.mixer.music.play(-1)
        sound.play()
    
    
    
    
    
        screen = pygame.display.set_mode((width, height))
        background_image = pygame.image.load(r'Game_project\Wheel_Of_Time\images\thumbs_up.png').convert_alpha()
        pygame.display.set_caption('Wheel Of Time')
        clock = pygame.time.Clock()
    
        thumbs_up_message = "You won!"
        intro_message = "Press S to Continue"
       
    
     
        stop_game = False
        while not stop_game:
            for event in pygame.event.get():
               
                if event.type == pygame.KEYDOWN:
                    if event.key == KEY_DOWN:
                        print ("")
                    elif event.key == KEY_S:
                        Sauron()
                        stop_game = True
                    elif event.key == KEY_LEFT:
                        print ("")
                    elif event.key == KEY_RIGHT:
                        print ("")
                if event.type == pygame.QUIT:
                    stop_game = True
    
    
            screen.blit(background_image,(0,0))
    
            font = pygame.font.Font(None, 25)
            intro_text = font.render(intro_message, True, (255, 255, 255))
            thumbs_up_text = font.render(thumbs_up_message, True, (255, 255, 255))
            screen.blit(intro_text, (200, 440))
            screen.blit(thumbs_up_text, (250, 340))
    
      
    
            pygame.display.update()
            clock.tick(60)
        pygame.mixer.music.stop()
        pygame.quit()
    
    def thumbs_up1():
        pygame.init()
        width = 500
        height = 500
    
        
    
      
        pygame.mixer.init()
        pygame.mixer.music.load(r'Game_project\Wheel_Of_Time\thumbs_up.ogg')
        sound = pygame.mixer.Sound(r'Game_project\Wheel_Of_Time\thumbs_up.ogg')
        pygame.mixer.music.play(-1)
        sound.play()
    
    
    
    
    
        screen = pygame.display.set_mode((width, height))
        background_image = pygame.image.load(r'Game_project\Wheel_Of_Time\images\thumbs_up.png').convert_alpha()
        pygame.display.set_caption('Wheel Of Time')
        clock = pygame.time.Clock()
    
        thumbs_up_message = "You won!"
        intro_message = "Press S to Continue"
       
    
     
        stop_game = False
        while not stop_game:
            for event in pygame.event.get():
               
                if event.type == pygame.KEYDOWN:
                    if event.key == KEY_DOWN:
                        print ("")
                    elif event.key == KEY_S:
                        dark_one()
                        stop_game = True
                    elif event.key == KEY_LEFT:
                        print ("")
                    elif event.key == KEY_RIGHT:
                        print ("")
                if event.type == pygame.QUIT:
                    stop_game = True
    
    
                screen.blit(background_image, (0,0))
    
            font = pygame.font.Font(None, 25)
            intro_text = font.render(intro_message, True, (255, 255, 255))
            thumbs_up_text = font.render(thumbs_up_message, True, (255, 255, 255))
            screen.blit(intro_text, (200, 440))
            screen.blit(thumbs_up_text, (250, 340))
    
      
    
            pygame.display.update()
            clock.tick(60)
        pygame.mixer.music.stop()
        pygame.quit()
    


    def thumbs_up2():
        pygame.init()
        width = 500
        height = 500
    
        
    
      
        pygame.mixer.init()
        pygame.mixer.music.load(r'Game_project\Wheel_Of_Time\thumbs_up.ogg')
        sound = pygame.mixer.Sound(r'Game_project\Wheel_Of_Time\thumbs_up.ogg')
        pygame.mixer.music.play(-1)
        sound.play()
    
    
    
    
    
        screen = pygame.display.set_mode((width, height))
        background_image = pygame.image.load(r'Game_project\Wheel_Of_Time\images\thumbs_up.png').convert_alpha()
        pygame.display.set_caption('Wheel Of Time')
        clock = pygame.time.Clock()
    
        thumbs_up_message = "You won!"
        intro_message = "Press S to Continue"
       
    
     
        stop_game = False
        while not stop_game:
            for event in pygame.event.get():
               
                if event.type == pygame.KEYDOWN:
                    if event.key == KEY_DOWN:
                        print ("")
                    elif event.key == KEY_S:
                        ending()
                        stop_game = True
                    elif event.key == KEY_LEFT:
                        print ("")
                    elif event.key == KEY_RIGHT:
                        print ("")
                if event.type == pygame.QUIT:
                    stop_game = True
    
    
            screen.blit(background_image, (0,0))
    
            font = pygame.font.Font(None, 25)
            intro_text = font.render(intro_message, True, (255, 255, 255))
            thumbs_up_text = font.render(thumbs_up_message, True, (255, 255, 255))
            screen.blit(intro_text, (200, 440))
            screen.blit(thumbs_up_text, (250, 340))
    
      
    
            pygame.display.update()
            clock.tick(60)
        pygame.mixer.music.stop()
        pygame.quit()

        

    def thumbs_down():
        pygame.init()
        width = 500
        height = 500
    
       
    
      
        pygame.mixer.init()
        pygame.mixer.music.load(r'Game_project\Wheel_Of_Time\thumbs_up.ogg')
        sound = pygame.mixer.Sound(r'Game_project\Wheel_Of_Time\thumbs_up.ogg')
        pygame.mixer.music.play(-1)
        sound.play()
    
    
    
    
    
        screen = pygame.display.set_mode((width, height))
        background_image = pygame.image.load(r'Game_project\Wheel_Of_Time\images\thumbs_up.png').convert_alpha()
        pygame.display.set_caption('Wheel Of Time')
        clock = pygame.time.Clock()
    
        thumbs_up_message = "You lose!"
        intro_message = "Press S to back"
       
    
     
        stop_game = False
        while not stop_game:
            for event in pygame.event.get():
               
                if event.type == pygame.KEYDOWN:
                    if event.key == KEY_DOWN:
                        print ("")
                    elif event.key == KEY_S:
                        intro()
                        stop_game = True
                    elif event.key == KEY_LEFT:
                        print ("")
                    elif event.key == KEY_RIGHT:
                        print ("")
                if event.type == pygame.QUIT:
                    stop_game = True
    
    
            screen.blit(background_image,(0,0))
    
            font = pygame.font.Font(None, 25)
            intro_text = font.render(intro_message, True, (255, 255, 255))
            thumbs_up_text = font.render(thumbs_up_message, True, (255, 255, 255))
            screen.blit(intro_text, (200, 440))
            screen.blit(thumbs_up_text, (250, 340))
    
      
    
            pygame.display.update()
            clock.tick(60)
        pygame.mixer.music.stop()
        pygame.quit()


        
    
    
    
    
    def ending():
        width = 500
        height = 500
    
        pygame.init()
    
        #Music
        pygame.mixer.init()
        pygame.mixer.music.load(r'Game_project\Wheel_Of_Time\wheel_of_time_introSong.ogg')
        pygame.mixer.music.play(-1)
    
        screen = pygame.display.set_mode((width, height))
        background_image = pygame.image.load(r'Game_project\Wheel_Of_Time\images\end_bg.png').convert_alpha()
        pygame.display.set_caption('Wheel Of Time')
        clock = pygame.time.Clock()
    
    
        ending_message = "You Won The Kingdom!"
       
    
        stop_game = False
        while not stop_game:
            for event in pygame.event.get():
               
                if event.type == pygame.KEYDOWN:
                    if event.key == KEY_Q:
                        stop_game = True
                    elif event.key == KEY_S:
                        stop_game = True
                    elif event.key == KEY_LEFT:
                        print ("")
                    elif event.key == KEY_RIGHT:
                        print ("")
                if event.type == pygame.QUIT:
                    stop_game = True
    
    
            screen.blit(background_image, (0,0))
    
            font = pygame.font.Font(None, 35) #25
            ending_text = font.render(ending_message, True, (255, 255, 255))
            screen.blit(ending_text, (100, 440))
    
            
            pygame.display.update()
            clock.tick(60)
    
        pygame.quit()
    
    
    
    
    
    
    
    def snowdead_fight():
       
        width = 500
        height = 500
    
    
        pygame.init()
    
    
        # #Music
        pygame.mixer.init()
        pygame.mixer.music.load(r'Game_project\Wheel_Of_Time\the-evil-fight.mp3')
        pygame.mixer.music.play(-1)
    
        
        sound = pygame.mixer.Sound(r'Game_project\Wheel_Of_Time\slash1.ogg')
    
    
        screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption('Wheel Of Time')
        clock = pygame.time.Clock()
    
        snowdead_fight_image = pygame.image.load(r'Game_project\Wheel_Of_Time\snowdead_fight.png').convert_alpha()
        
    
        #RPG Data
        hero_health = 30
        hero_damage = 4
    
        orc_health = 30
        orc_damage = 4
    
        hero_message = "Press A to attack"
        orc_message = ""
        health_message = "Moiraine damodred: %s/30HP" % hero_health
        orc_health_message = "Snow dead: %s/30HP" % orc_health
    
        #start_time = pygame.time.get_ticks()
        #timer_font = pygame.font.Font(None, 36)
        #timer_duration = 60  # 60 seconds
    
        stop_game = False
        while not stop_game and orc_health > 0 and hero_health > 0:
            for event in pygame.event.get():
                # Event handling
                if event.type == pygame.KEYDOWN:
                    if event.key == KEY_DOWN:
                        print ("Invalid Input")
                    elif event.key == KEY_A:
                        sound.play()
                        hero_damage = random.randrange(1,6)
                        orc_damage = random.randrange(1,6)
                        hero_message = "You attack Snow dead for %d damage!" % hero_damage
                        orc_message = "Snow dead attacks you for %d damage!" % orc_damage
                        orc_health -= hero_damage
                        hero_health -= orc_damage
                        health_message = "Moiraine damodred: %s/30HP" %str(hero_health)
                        orc_health_message = "Snow dead: %s/30HP" %str(orc_health)
                    elif event.key == KEY_LEFT:
                      print ("Invalid input")
                    elif event.key == KEY_RIGHT:
                      print ("Invalid input")
    
            
                        
            
                    if event.type == pygame.QUIT:
                       stop_game = True
    
    
    
            
    
            screen.blit(snowdead_fight_image, (0, 0))
    
            #200, 200, 100, 100
            pygame.draw.rect(screen, (0, 0, 0), (0, 400, 500, 100), 0)
            font = pygame.font.Font(None, 25)
            text = font.render("Snow dead: I'll destroy you Moiraine damodred!", True, (255, 255, 255))
            #attack_text = font.render("Press UP to attack", True, (255, 255, 255))
            hero_attack_text = font.render(hero_message, True, (255, 255, 255))
            orc_attack_text = font.render(orc_message, True, (255, 0, 0))
            health_text = font.render(health_message, True, (255, 255, 255))
            orc_health_text = font.render(orc_health_message, True, (255, 255, 255))
            screen.blit(text, (0, 400))
            #screen.blit(attack_text, (0, 450))
            screen.blit(hero_attack_text, (0, 440))
            screen.blit(orc_attack_text, (0, 460))
            screen.blit(health_text, (320, 400))
            screen.blit(orc_health_text, (320, 420))
            pygame.display.update()
             
    
              # Display timer
            #timer_text = timer_font.render("Time Left: {}s".format(timer_duration - elapsed_time), True, WHITE)
            #screen.blit(timer_text, (10, 10))
    
            #pygame.display.flip()
            
            clock.tick(60)
    
        if orc_health > 0:
           
            thumbs_down()
        elif hero_health > 0:
          
            thumbs_up()
    
        pygame.quit()
    
    
    
    
    
    def sauron_fight():
        # declare the size of the canvas
        width = 500
        height = 500
    
    
        pygame.init()
    
    
        # #Music
        pygame.mixer.init()
        pygame.mixer.music.load(r'Game_project\Wheel_Of_Time\sauron_uch.mp3')
        pygame.mixer.music.play(-1)
    
        #Sound effect
        sound = pygame.mixer.Sound(r'Game_project\Wheel_Of_Time\slash1.ogg')
    
    
        screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption('Wheel Of Time')
        clock = pygame.time.Clock()
    
        orc_image = pygame.image.load(r'Game_project\Wheel_Of_Time\images\sauron_fight.png').convert_alpha()
      
    
       
        hero_health = 40
        hero_damage = 4
    
        orc_health = 40
        orc_damage = 4
    
        hero_message = "Press A to attack"
        orc_message = ""
        health_message = "Moiraine damodred: %s/40HP" % hero_health
        orc_health_message = "The Sauron: %s/40HP" % orc_health
    
        stop_game = False
        while not stop_game and orc_health > 0 and hero_health > 0:
            for event in pygame.event.get():
                # Event handling
                if event.type == pygame.KEYDOWN:
                    if event.key == KEY_DOWN:
                        print ("Invalid Input")
                    elif event.key == KEY_A:
                        sound.play()
                        hero_damage = random.randrange(1,6)
                        orc_damage = random.randrange(1,6)
                        hero_message = "You attack The Sauron for %d damage!" % hero_damage
                        orc_message = "The Sauron attacks you for %d damage!" % orc_damage
                        orc_health -= hero_damage
                        hero_health -= orc_damage
                        health_message = "Moiraine damodred: %s/30HP" %str(hero_health)
                        orc_health_message = "The Sauron: %s/30HP" %str(orc_health)
                    elif event.key == KEY_LEFT:
                        print ("Invalid input")
                    elif event.key == KEY_RIGHT:
                        print ("Invalid input")
                if event.type == pygame.QUIT:
                    stop_game = True
    
    
            screen.blit(orc_image, (0, 0))
    
            #200, 200, 100, 100
            pygame.draw.rect(screen, (0, 0, 0), (0, 400, 500, 100), 0)
            font = pygame.font.Font(None, 25)
            text = font.render("The Sauron: RAAAAAAAAARGH!", True, (255, 255, 255))
           
            hero_attack_text = font.render(hero_message, True, (255, 255, 255))
            orc_attack_text = font.render(orc_message, True, (255, 0, 0))
            health_text = font.render(health_message, True, (255, 255, 255))
            orc_health_text = font.render(orc_health_message, True, (255, 255, 255))
            screen.blit(text, (0, 400))
            #screen.blit(attack_text, (0, 450))
            screen.blit(hero_attack_text, (0, 440))
            screen.blit(orc_attack_text, (0, 460))
            screen.blit(health_text, (320, 400))
            screen.blit(orc_health_text, (320, 420))
            pygame.display.update()
    
            clock.tick(60)
    
        if orc_health > 0:
          
            thumbs_down()
        elif hero_health > 0:
           
            thumbs_up1()
    
        pygame.quit()
    
    
    
    def Dark_One_fight():
     
        width = 500
        height = 500
    
    
        pygame.init()
    
    
        # #Music
        pygame.mixer.init()
        pygame.mixer.music.load(r'Game_project\Wheel_Of_Time\dark_one.mp3')
        pygame.mixer.music.play(-1)
    
        #Sound effect
        sound = pygame.mixer.Sound(r'Game_project\Wheel_Of_Time\slash1.ogg')
    
    
        screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption('Wheel Of Time')
        clock = pygame.time.Clock()
    
      
        orc_image = pygame.image.load(r'Game_project\Wheel_Of_Time\Dark_one-fight.png').convert_alpha()
      
    
    
      
        hero_health = 40
        hero_damage = 4
    
        orc_health = 40
        orc_damage = 4
    
        hero_message = "Press A to attack"
        orc_message = ""
        health_message = "Moiraine damodren: %s/40HP" % hero_health
        orc_health_message = "dark one: %s/50HP" % orc_health
    
        stop_game = False
        while not stop_game and orc_health > 0 and hero_health > 0:
            for event in pygame.event.get():
                # Event handling
                if event.type == pygame.KEYDOWN:
                    if event.key == KEY_DOWN:
                        print ("Invalid Input")
                    elif event.key == KEY_A:
                        sound.play()
                        hero_damage = random.randrange(1,6)
                        orc_damage = random.randrange(1,6)
                        hero_message = "You attack dark one for %d damage!" % hero_damage
                        orc_message = "dark one attacks you for %d damage!" % orc_damage
                        orc_health -= hero_damage
                        hero_health -= orc_damage
                        health_message = "Moiraine damodren: %s/30HP" %str(hero_health)
                        orc_health_message = "dark one: %s/30HP" %str(orc_health)
                    elif event.key == KEY_LEFT:
                        print ("Invalid input")
                    elif event.key == KEY_RIGHT:
                        print ("Invalid input")
                if event.type == pygame.QUIT:
                    stop_game = True
    
           
    
            screen.blit(orc_image, (0, 0))
    
            #200, 200, 100, 100
            pygame.draw.rect(screen, (0, 0, 0), (0, 400, 500, 100), 0)
            font = pygame.font.Font(None, 25)
            text = font.render("dark one: I'm gonna squash you!", True, (255, 255, 255))
            #attack_text = font.render("Press UP to attack", True, (255, 255, 255))
            hero_attack_text = font.render(hero_message, True, (255, 255, 255))
            orc_attack_text = font.render(orc_message, True, (255, 0, 0))
            health_text = font.render(health_message, True, (255, 255, 255))
            orc_health_text = font.render(orc_health_message, True, (255, 255, 255))
            screen.blit(text, (0, 400))
            #screen.blit(attack_text, (0, 450))
            screen.blit(hero_attack_text, (0, 440))
            screen.blit(orc_attack_text, (0, 460))
            screen.blit(health_text, (320, 400))
            screen.blit(orc_health_text, (320, 420))
            pygame.display.update()
    
            clock.tick(60)
    
        if orc_health > 0:
            #print "You died."
            thumbs_down()
        elif hero_health > 0:
            #print "Orc died."
            thumbs_up2()
    
        pygame.quit()
    
    
    
    
    
    
    def snow_dead():
       
        class Character(object):
            def __init__(self, x, y, image):
                self.x = x
                self.y = y
                self.x_dir = 1
                self.y_dir = 1
                self.image = image
                self.alive = True
    
    
            def displayCharacter(self,screen):
                if self.alive == True:
                    screen.blit(self.image, (self.x,self.y))
                else:
                    print ("dead")
    
            def move_character(self):
                self.x += self.x_dir
                self.y += self.y_dir
    
            def change_direction(self):
    
                rand_direction = random.randint(0,7)
    
                if rand_direction == 0:   # top or north
                    self.x_dir = 0
                    self.y_dir = -1
    
                elif rand_direction == 1:  #right or east
                    self.x_dir = 1
                    self.y_dir = 0
    
                elif rand_direction == 2:  #down or south
                    self.x_dir =0
                    self.y_dir = 1
    
                elif rand_direction == 3:  #left or west
                    self.x_dir =-1
                    self.y_dir = 0
    
                elif rand_direction == 4:   # Northeast - topright
                    self.x_dir = 1
                    self.y_dir = -1
    
                elif rand_direction == 5:  # Northwest - top left
                    self.x_dir = -1
                    self.y_dir = -1
    
                elif rand_direction == 6:  # Southwest - bottom left
                    self.x_dir = -1
                    self.y_dir = 1
    
                elif rand_direction == 7:  # South east - bottom right
                    self.x_dir = 1
                    self.y_dir = 1
    
            def off_screen(self):
                if self.y < 0:      #top
                    self.y =  500
                else:
                    self.y -= 5
    
                if self.x > 500:    #right
                    self.x = 0
                else:
                    self.x += 5
    
                if self.y > 500:     #down
                    self.y =  0
                else:
                    self.y += 5
    
                if self.x < 0:       #left
                    self.x =  500
                else:
                    self.x -= 5
    
    
        class snowdead(Character):
            def __init__(self, x, y):
                self.image = pygame.image.load(r'Game_project\Wheel_Of_Time\images\snowdead.png').convert_alpha()
                self.x = x
                self.y = y
                self.x_dir = 2
                self.y_dir = 0
                self.alive = True
    
        class Ball(Character):
            def __init__(self, x, y):
                self.image = pygame.image.load(r'Game_project\Wheel_Of_Time\images\moraine.png').convert_alpha()
                self.x = x
                self.y = y
                self.speed_x = 0.5
                self.speed_y = 0.5
                self.alive = True
    
            def update(self):
                self.x += self.speed_x
                self.y += self.speed_y
    
           
    
            
            def off_screen(self):
                if self.y < 0:      #top
                    self.y = 0
    
                if self.x > 460:    #right
                    self.x = 460
    
                if self.y >= 445:     #down
                    self.y =  445
    
                if self.x < 0:       #left
                    self.x =  0
    
           
       
        #Screen
        width = 500
        height = 500
       
    
    
    
        pygame.init()
    
        #Music
        pygame.mixer.init()
        pygame.mixer.music.load(r'Game_project\Wheel_Of_Time\wheel_of_time_introSong.ogg')
        pygame.mixer.music.play(-1)
    
        screen = pygame.display.set_mode((width, height))
        background_image = pygame.image.load(r'Game_project\Wheel_Of_Time\winter_fall_map.png').convert_alpha()
        monster = pygame.image.load(r'Game_project\Wheel_Of_Time\images\snowdead.png').convert_alpha()
        ball = pygame.image.load(r'Game_project\Wheel_Of_Time\images\moraine.png').convert_alpha()
        pygame.display.set_caption('My Game')
        clock = pygame.time.Clock()
    
        #change_dir_countdown = 120
    
       
    
        monster = snowdead(50,50)
        ball = Ball(256,240)
    
    
        stop_game = False
        change_dir_counter = 0       # original change_dir_count
        while not stop_game:
            for event in pygame.event.get():
    
    
    
    
            
                if event.type == pygame.KEYDOWN:
                   
                    if event.key == pygame.K_DOWN:
                        ball.speed_y = 1
                    elif event.key == pygame.K_UP:
                        ball.speed_y = -1
                    elif event.key == pygame.K_LEFT:
                        ball.speed_x = -1
                    elif event.key == pygame.K_RIGHT:
                        ball.speed_x = 1
                if event.type == pygame.KEYUP:
                 
                    if event.key == pygame.K_DOWN:
                        ball.speed_y = 0
                    elif event.key == pygame.K_UP:
                        ball.speed_y = 0
                    elif event.key == pygame.K_LEFT:
                        ball.speed_x = 0
                    elif event.key == pygame.K_RIGHT:
                        ball.speed_x = 0
    
                # Event handling
    
                if event.type == pygame.QUIT:
                    stop_game = True
      
    
            monster.move_character()   
    
    
            change_dir_counter += 1
            if change_dir_counter == 120:
                monster.change_direction()  
                change_dir_counter = 0
    
            monster.off_screen()             
            ball.off_screen()               
    
    
            #Colission Detection
            if ball.x + 32 < monster.x:
                pass
                # print "No Collision"
            elif monster.x + 32 < ball.x:
                pass
                # print "No Collision"
            elif ball.y + 32 < monster.y:
                pass
                # print "No Collision"
            elif monster.y + 32 < ball.y:
                pass
                # print "No Collision"
            else:
                #print "Collision!"
                monster.alive = False
                snowdead_fight()
                break
    
    
    
           
            ball.update()
    
            
    
            screen.blit(background_image, (0,0))
           
            monster.displayCharacter(screen)
            ball.displayCharacter(screen)
            
            # Game display
    
            pygame.display.update()
            clock.tick(60)
    
        pygame.quit()
    
    
    
    
    def Sauron():
    
        class Character(object):
            def __init__(self, x, y, image):
                self.x = x
                self.y = y
                self.x_dir = 1
                self.y_dir = 1
                self.image = image
                self.alive = True
    
    
            def displayCharacter(self,screen):
                if self.alive == True:
                    screen.blit(self.image, (self.x,self.y))
                else:
                    print ("dead")
    
            def move_character(self):
                self.x += self.x_dir
                self.y += self.y_dir
    
            def change_direction(self):
    
                rand_direction = random.randint(0,7)
    
                if rand_direction == 0:   
                    self.x_dir = 0
                    self.y_dir = -1
    
                elif rand_direction == 1:  
                    self.x_dir = 1
                    self.y_dir = 0
    
                elif rand_direction == 2:  
                    self.x_dir =0
                    self.y_dir = 1
    
                elif rand_direction == 3: 
                    self.x_dir =-1
                    self.y_dir = 0
    
                elif rand_direction == 4:   
                    self.x_dir = 1
                    self.y_dir = -1
    
                elif rand_direction == 5: 
                    self.x_dir = -1
                    self.y_dir = -1
    
                elif rand_direction == 6:  
                    self.x_dir = -1
                    self.y_dir = 1
    
                elif rand_direction == 7: 
                    self.x_dir = 1
                    self.y_dir = 1
    
            def off_screen(self):
                if self.y < 0:      
                    self.y =  500
                else:
                    self.y -= 5
    
                if self.x > 500:   
                    self.x = 0
                else:
                    self.x += 5
    
                if self.y > 500:     
                    self.y =  0
                else:
                    self.y += 5
    
                if self.x < 0:      
                    self.x =  500
                
                else:
                    self.x -= 5
    
    
        class sauron(Character):
            def __init__(self, x, y):
                self.image = pygame.image.load(r'Game_project\Wheel_Of_Time\images\sauron.png').convert_alpha()
                self.x = x
                self.y = y
                self.x_dir = 2
                self.y_dir = 0
                self.alive = True
    
        #Transforming to Ball
        class Ball(Character):
            def __init__(self, x, y):
                self.image = pygame.image.load(r'Game_project\Wheel_Of_Time\images\moraine.png').convert_alpha()
                self.x = x
                self.y = y
                self.speed_x = 0
                self.speed_y = 0
                self.alive = True
    
            def update(self):
                self.x += self.speed_x
                self.y += self.speed_y
    
           
            def off_screen(self):
                if self.y < 0:     
                    self.y = 0
    
                if self.x > 460:    
                    self.x = 460
    
                if self.y >= 445:    
                    self.y =  445
    
                if self.x < 0:     
                    self.x =  0
    
        #Screen
        width = 500
        height = 500
        # blue_color = (97, 159, 182)
    
        pygame.init()
    
        #Music
        pygame.mixer.init()
        pygame.mixer.music.load(r'Game_project\Wheel_Of_Time\wheel_of_time_introSong.ogg')
        pygame.mixer.music.play(-1)
    
        screen = pygame.display.set_mode((width, height))
        background_image = pygame.image.load(r'Game_project\Wheel_Of_Time\images\battle field.png').convert_alpha()
        monster = pygame.image.load(r'Game_project\Wheel_Of_Time\images\sauron.png').convert_alpha()
        ball = pygame.image.load(r'Game_project\Wheel_Of_Time\images\moraine.png').convert_alpha()
        pygame.display.set_caption('Wheel OF Time')
        clock = pygame.time.Clock()
    
        #change_dir_countdown = 120
    
        # Game initialization
    
        monster = sauron(50,50)
        ball = Ball(256,240)
    
    
        stop_game = False
        change_dir_counter = 0       
        while not stop_game:
            for event in pygame.event.get():
    
    
    
    
                #Ball Smooth keys
                if event.type == pygame.KEYDOWN:
                   
                    if event.key == pygame.K_DOWN:
                        ball.speed_y = 1
                    elif event.key == pygame.K_UP:
                        ball.speed_y = -1
                    elif event.key == pygame.K_LEFT:
                        ball.speed_x = -1
                    elif event.key == pygame.K_RIGHT:
                        ball.speed_x = 1
                if event.type == pygame.KEYUP:
                    # deactivate the cooresponding speeds
                    # when an arrow key is released
                    if event.key == pygame.K_DOWN:
                        ball.speed_y = 0
                    elif event.key == pygame.K_UP:
                        ball.speed_y = 0
                    elif event.key == pygame.K_LEFT:
                        ball.speed_x = 0
                    elif event.key == pygame.K_RIGHT:
                        ball.speed_x = 0
    
                # Event handling
    
                if event.type == pygame.QUIT:
                    stop_game = True
            # Game logic
    
            monster.move_character()    #moves monster around
    
    
            change_dir_counter += 1
            if change_dir_counter == 120:
                monster.change_direction()   
                change_dir_counter = 0
    
            monster.off_screen()             
            ball.off_screen()               
    
    
            #Colission Detection
            if ball.x + 32 < monster.x:
                pass
                # print "No Collision"
            elif monster.x + 32 < ball.x:
                pass
                # print "No Collision"
            elif ball.y + 32 < monster.y:
                pass
                # print "No Collision"
            elif monster.y + 32 < ball.y:
                pass
                # print "No Collision"
            else:
                #print "Collision!"
                monster.alive = False
                sauron_fight()
                break
    
    
    
            
            ball.update()
    
           
    
            screen.blit(background_image, (0,0))
            # screen.blit(monster, (monster.x,monster.y))
            monster.displayCharacter(screen)
            ball.displayCharacter(screen)
            
    
            pygame.display.update()
            clock.tick(60)
    
        pygame.quit()
    
    
    
    
    def dark_one():
    
        class Character(object):
            def __init__(self, x, y, image):
                self.x = x
                self.y = y
                self.x_dir = 1
                self.y_dir = 1
                self.image = image
                self.alive = True
    
    
            def displayCharacter(self,screen):
                if self.alive == True:
                    screen.blit(self.image, (self.x,self.y))
                else:
                    print ("dead")
    
            def move_character(self):
                self.x += self.x_dir
                self.y += self.y_dir
    
            def change_direction(self):
    
                rand_direction = random.randint(0,7)
    
                if rand_direction == 0:   # top or north
                    self.x_dir = 0
                    self.y_dir = -1
    
                elif rand_direction == 1:  #right or east
                    self.x_dir = 1
                    self.y_dir = 0
    
                elif rand_direction == 2:  #down or south
                    self.x_dir =0
                    self.y_dir = 1
    
                elif rand_direction == 3:  #left or west
                    self.x_dir =-1
                    self.y_dir = 0
    
                elif rand_direction == 4:   # Northeast - topright
                    self.x_dir = 1
                    self.y_dir = -1
    
                elif rand_direction == 5:  # Northwest - top left
                    self.x_dir = -1
                    self.y_dir = -1
    
                elif rand_direction == 6:  # Southwest - bottom left
                    self.x_dir = -1
                    self.y_dir = 1
    
                elif rand_direction == 7:  # South east - bottom right
                    self.x_dir = 1
                    self.y_dir = 1
    
            def off_screen(self):
                if self.y < 0:      #top
                    self.y =  500
                else:
                    self.y -= 5
    
                if self.x > 500:    #right
                    self.x = 0
                else:
                    self.x += 5
    
                if self.y > 500:     #down
                    self.y =  0
                else:
                    self.y += 5
    
                if self.x < 0:       #left
                    self.x =  500
                else:
                    self.x -= 5
    
    
        class darkone(Character):
            def __init__(self, x, y):
                self.image = pygame.image.load(r'Game_project\Wheel_Of_Time\images\dark_one .png').convert_alpha()
                self.x = x
                self.y = y
                self.x_dir = 2
                self.y_dir = 0
                self.alive = True
    
        #Transforming to Ball
        class Ball(Character):
            def __init__(self, x, y):
                self.image = pygame.image.load(r'Game_project\Wheel_Of_Time\images\moraine.png').convert_alpha()
                self.x = x
                self.y = y
                self.speed_x = 0
                self.speed_y = 0
                self.alive = True
    
            def update(self):
                self.x += self.speed_x
                self.y += self.speed_y
    
           
            def off_screen(self):
                if self.y < 0:      #top
                    self.y = 0
    
                if self.x > 460:    #right
                    self.x = 460
    
                if self.y >= 445:     #down
                    self.y =  445
    
                if self.x < 0:       #left
                    self.x =  0
    
    
        #Screen
        width = 500
        height = 500
        # blue_color = (97, 159, 182)
    
        pygame.init()
    
        #Music
        pygame.mixer.init()
        pygame.mixer.music.load(r'Game_project\Wheel_Of_Time\wheel_of_time_introSong.ogg')
        pygame.mixer.music.play(-1)
    
        screen = pygame.display.set_mode((width, height))
        background_image = pygame.image.load(r'Game_project\Wheel_Of_Time\images\dark_bg.png').convert_alpha()
        monster = pygame.image.load(r'Game_project\Wheel_Of_Time\images\dark_one .png').convert_alpha()
        ball = pygame.image.load(r'Game_project\Wheel_Of_Time\images\moraine.png').convert_alpha()
        pygame.display.set_caption('Wheel Of Time')
        clock = pygame.time.Clock()
    
        #change_dir_countdown = 120
    
        # Game initialization
    
        monster = darkone(50,50)
        ball = Ball(256,240)
    
    
        stop_game = False
        change_dir_counter = 0      
        while not stop_game:
            for event in pygame.event.get():
    
    
    
    
                #Ball Smooth keys
                if event.type == pygame.KEYDOWN:
                  
                    if event.key == pygame.K_DOWN:
                        ball.speed_y = 1
                    elif event.key == pygame.K_UP:
                        ball.speed_y = -1
                    elif event.key == pygame.K_LEFT:
                        ball.speed_x = -1
                    elif event.key == pygame.K_RIGHT:
                        ball.speed_x = 1
                if event.type == pygame.KEYUP:
                   
                    if event.key == pygame.K_DOWN:
                        ball.speed_y = 0
                    elif event.key == pygame.K_UP:
                        ball.speed_y = 0
                    elif event.key == pygame.K_LEFT:
                        ball.speed_x = 0
                    elif event.key == pygame.K_RIGHT:
                        ball.speed_x = 0
    
                # Event handling
    
                if event.type == pygame.QUIT:
                    stop_game = True
           
    
            monster.move_character()  
    
    
    
            change_dir_counter += 1
            if change_dir_counter == 120:
                monster.change_direction()  
                change_dir_counter = 0
    
            monster.off_screen()            
            ball.off_screen()                
    
    
            #Colission Detection
            if ball.x + 32 < monster.x:
                pass
                # print "No Collision"
            elif monster.x + 32 < ball.x:
                pass
                # print "No Collision"
            elif ball.y + 32 < monster.y:
                pass
                # print "No Collision"
            elif monster.y + 32 < ball.y:
                pass
                # print "No Collision"
            else:
                #print "Collision!"
                monster.alive = False
                Dark_One_fight()
                break
    
    
    
            # Game logic
            ball.update()
    
            #screen.fill(blue_color)
    
            screen.blit(background_image, (0,0))
            # screen.blit(monster, (monster.x,monster.y))
            monster.displayCharacter(screen)
            ball.displayCharacter(screen)
            #screen.blit(monster, (x_dir,y_dir))
            # screen.blit(hero, (256,240))
    
            # Game display
    
            pygame.display.update()
            clock.tick(60)
    
        pygame.quit()
    
    
    def main():
        intro()
        #snow_dead()
        #thumbs_up()
        #Sauron()
        #thumbs_up()
        #dark_one()
        #thumbs_up()
        #ending()
    
    if __name__ == '__main__':
        main()
    
    # Insert your Game 2 code here
    pass
    
    

# Main menu loop
running = True
while running:
    screen.fill(GREEN)
    
    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                selected_option = (selected_option - 1) % len(game_options)
            elif event.key == pygame.K_DOWN:
                selected_option = (selected_option + 1) % len(game_options)
            elif event.key == pygame.K_RETURN:
                if selected_option == len(game_options) - 1:
                    pygame.quit()
                    sys.exit()
                # Launch selected game
                elif selected_option == 0:
                    game1()
                    #code to launch Game 1
                elif selected_option == 1:
                    game2()
                    #code to launch Game 2
    
    # Render menu options
    for i, option in enumerate(game_options):
        text = font.render(option, True, BLACK if i == selected_option else WHITE)
        text_rect = text.get_rect(center=(screen_width // 2, 200 + i * 50))
        screen.blit(text, text_rect)
    
    pygame.display.flip()

# Quit Pygame
pygame.quit()
