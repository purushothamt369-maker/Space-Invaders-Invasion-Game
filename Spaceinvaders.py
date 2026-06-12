# This line imports pygame
import pygame
# This line imports random
import random
# This line imorts sys
import sys

# This line starts the game and starts the modules
pygame.init()

# This line creates the constants WIDTH,HEIGHT with values W=600 and H=600
WIDTH,HEIGHT=600,600
# This line will create the screen
screen=pygame.display.set_mode((WIDTH,HEIGHT))
# This line will create a caption
pygame.display.set_caption("Space shooter")

# This line will create the rgb colour for RED
RED=(136, 8, 8)
# This line will create the rgb colour for GREEN
GREEN=(79, 138, 57)
# This line will create the rgb colour for ORANGE
ORANGE=(255, 165, 0)
# This line will create the rgb colour for WHITE
WHITE=(255,255,255)
# This line will create the rgb colour for the BAGROUND
BGCOLOR=(40, 42, 54)

# This line will create the variable clock that creates the frames
clock=pygame.time.Clock()
# This line will create the constant FPS with the fullform Frames Per Second 
FPS=60

# These lines are related to the the player shooter.
player_ing=pygame.Surface((50,40))
player_ing.fill(RED)
player_x=WIDTH//2-25
player_y=HEIGHT-60
player_speed=5

# These lines are related to the bullet.
bullet_ing=pygame.Surface((5,10))
bullet_ing.fill(ORANGE)
bullets=[]
bullet_speed=17

# These lines are related to the enemy.
enemy_ing=pygame.Surface((40,30))
enemy_ing.fill(GREEN)
enemies=[]
enemy_speed=3
enemy_spawn_delay=30
enemy_timer=0
# This line will create the score 
score=0
# This line will create the font
font=pygame.font.SysFont(None,30)
# These line will make All the text in the program visible I mean the game .
def draw_text(text,x,y):
    # These lines will render the screen and show the image.
    img=font.render(text,True,WHITE)
    screen.blit(img,(x,y))
    # These line will keep the game running until it's end I mean it is an endless game you can play until well I will most likely say it is a forever game you can play forever only make sure the battery won't die.
running=True

while running:
    clock.tick(FPS)
    screen.fill(BGCOLOR)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
# These lines will make the shooter move left and right pressing the right and left key and make the bullets shoot when space bar key is pressed.         
    keys=pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x>0:
        player_x-=player_speed
    if keys[pygame.K_RIGHT] and player_x:
        player_x+=player_speed
    if keys[pygame.K_SPACE]:
        if len(bullets)<5:
            bullets.append([player_x+22,player_y])
    for bullet in bullets[:]:
        bullet[1]-=bullet_speed
        if bullet[1]<0:
            bullets.remove(bullet)
            # These line will make the enemy come from different directions and duplicate them and make a n enemy disappear when a bullet hits it.
    enemy_timer+=1
    if enemy_timer>enemy_spawn_delay:
        enemy_x=random.randint(0,WIDTH-40)
        enemies.append([enemy_x,0])
        enemy_timer=0
    for enemy in enemies[:]:
        enemy[1]+=enemy_speed
        if enemy[1]>HEIGHT:
            enemies.remove(enemy)
    for bullet in bullets[:]:
        for enemy in enemies[:]:
            if (bullet[0] in range(enemy[0],enemy[0]+40) and bullet[1] in range(enemy[1]+30)):
                bullets.remove(bullet)
                enemies.remove(enemy)
                score+=1
                break
     # This line will make the player visible on the game screen       
    screen.blit(player_ing,(player_x,player_y))
    # this line will create the for loop which will make every single bullet be visible on the game screen.
    for bullet in bullets:
        screen.blit(bullet_ing,(bullet[0],bullet[1]))
    # this line will create the for loop which will make every single enemy be visible on the game screen.    
    for enemy in enemies:
        screen.blit(enemy_ing,(enemy[0],enemy[1]))
    # this line will draw the text on the game screen.    
    draw_text(f"score:{score}",10,10)
    # this line will update all the things.
    pygame.display.update()
# these lines will stop the game.     
pygame.quit()
sys.exit()        