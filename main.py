import pygame
import os
import random
import sys
import math

pygame.display.init()
clock = pygame.time.Clock()

screen_width=700
screen_height=700
enemyhealth = 100
playerhealth = 100
state = None

screen=pygame.display.set_mode([screen_width, screen_height])
pygame.display.set_caption("SUPER AWESOME HORSE RPG BATTLE PLINKO")

slots = ["x","a","s","h","s","a","x"]
mousex, mousey, mousedist = 0, 0, 0
pygame.mouse.set_cursor(*pygame.cursors.arrow)
running = True

tiles = []

def addtile(x, y):
    tiles.append((x,y))

def dlssactivator(bool):
    dlss = bool
    print(f"DLSS? {dlss}")
    
dlssactivator(True)

def bbcollision(x1, y1, w1, h1, x2, y2, w2, h2):
    return (x1 < x2 + w2 and x1 + w1 > x2 and y1 < y2 + h2 and y1 + h1 > y2)

def loadimages(folder="data"):
    if getattr(sys, "frozen", False):
        folder = os.path.join(sys._MEIPASS, folder)
    else:
        folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), folder)

    images = {}

    for filename in os.listdir(folder):
        path = os.path.join(folder, filename)

        if filename.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
            name = os.path.splitext(filename)[0]
            images[name] = pygame.image.load(path).convert_alpha()

    return images

images = loadimages()

def drawimage(x,y,w,h,image):
    img = pygame.transform.scale(images[image], (w, h))
    screen.blit(img, (x - w/2, y - h/2))

def drawline(x1,y1,x2,y2,color,width):
    pygame.draw.line(screen, color, (x1,y1), (x2,y2), width=width)

def drawrect(x,y,w,h,color):
    pygame.draw.rect(screen, color, pygame.Rect(x-(w/2), y-(h/2), w, h))

def resetball():
    global ballx, bally, ballxv, ballyv, fired
    ballx, bally, ballxv, ballyv = screen_width/2, 120, 0, 0
    fired = False

resetball()

addtile(0, 300)
addtile(175, 300)
addtile(350, 300)
addtile(525, 300)
addtile(700, 300)

addtile(0, 500)
addtile(175, 500)
addtile(350, 500)
addtile(525, 500)
addtile(700, 500)

resetball()
prevmouse = False

while running:
    
    screen.fill(pygame.Color(255,255,255))

    prevballyv = ballyv
    if fired:
        ballyv += .09
        bally += ballyv
        ballx += ballxv
        ballxv = ballxv * .995

    drawrect(20, 150 - enemyhealth/2, 30, enemyhealth, pygame.Color(255,0,0))
    drawrect(680, 150 - playerhealth/2, 30, playerhealth, pygame.Color(0,255,0))

    for tile in tiles:
        x,y = tile

        drawimage(x, y, 32, 32, "tile")
        if fired:
            if bbcollision(ballx, bally, 32, 32, x, y, 32, 32):
                ballyv = ballyv * -.98
                bally += ballyv
                ballxv = (ballx - x + random.randint(-2,2))*.1

    # i have bags under my eyes rn i look like im dying making the STUPID HORSE PLINKO GAME
    # wasting my life smh...

    x = 35
    for icon in slots:
        if icon == "x":
            drawimage(x, 636, 32, 32, "frog")
        elif icon == "a":
            drawimage(x, 636, 32, 32, "sword")
        elif icon == "s":
            drawimage(x, 636, 32, 32, "shield")
        elif icon == "h":
            drawimage(x, 636, 32, 32, "thebob")
        
        x += 100

    if bally + 16 >= screen_height:
        ballyv *= -0.5
        ballxv *= .8
        bally = screen_height - 16

    if ballx + 16 >= screen_width:
        ballxv *= -1
        ballx = screen_width - 16

    if ballx - 16 <= 0:
        ballxv *= -1
        ballx = 16

    if bally >= 650 and abs(ballyv) < 0.025:
        slot = int(ballx / (screen_width / 7))
        slot = max(0, min(6, slot))
        print(slots[slot])
        if slots[slot] == "s":
            playerhealth -= random.randint(5, 15)
        if slots[slot] == "a":
            playerhealth -= random.randint(0, 5)
            enemyhealth -= random.randint(15, 30)
        if slots[slot] == "x":
            playerhealth -= random.randint(15, 20)
        if slots[slot] == "h":
            playerhealth += random.randint(5, 15)

        resetball()

    if playerhealth <= 0:
        state = "lose"
        print("You lose!")
        running = False

    if enemyhealth <= 0:
        state = "win"
        print("You win!")
        running = False
        
    drawimage(ballx, bally, 32, 32, "horse")
    drawimage(screen_width/2, 32, 82, 81, "bear")

    mousex, mousey = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    Lmousedown = pygame.mouse.get_pressed()[0]

    if not fired:
        mousedist = math.sqrt((screen_width/2 - mousex)**2 +(120 - mousey)**2)

        speed = 8

        dx = mousex - screen_width/2
        dy = mousey - 120

        ballxv = dx / mousedist * speed
        ballyv = dy / mousedist * speed

    Rmousedown = pygame.mouse.get_pressed()[2]

    if prevmouse == True and Lmousedown == False:
            fired = True
            print("BANG")
            mousex, mousey = pygame.mouse.get_pos()
    elif Lmousedown == True and not fired:
        drawline(screen_width/2, 120, mousex, mousey, pygame.Color(0,0,0), 5)

    prevmouse = Lmousedown

    pygame.display.flip()
    clock.tick(60)

try:
    pygame.font.init()
    font = pygame.font.SysFont(None, 80)
    smallfont = pygame.font.SysFont(None, 30)

    while True:
        screen.fill((0, 0, 0))

        if state == "win":
            text = font.render("YOU WIN!", True, (255, 255, 255))
        else:
            text = font.render("YOU LOSE!", True, (255, 255, 255))

        screen.blit(text, text.get_rect(center=(350, 300)))

        exittext = smallfont.render("Press ESC to exit", True, (180, 180, 180))
        screen.blit(exittext, exittext.get_rect(center=(350, 380)))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    raise SystemExit
                if event.key == pygame.K_c and pygame.key.get_mods() & pygame.KMOD_CTRL:
                    pygame.quit()
                    raise SystemExit

        pygame.display.flip()
        clock.tick(60)

except KeyboardInterrupt:
    pygame.quit()