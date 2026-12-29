"""
Very buggy simple apple catching game
"""
import asyncio
import pygame
import random
import math
import time

pygame.init()

screen = pygame.display.set_mode((900,600))

name = pygame.display.set_caption("Apple Catcher")
icon = pygame.image.load("assets/apple.png")
pygame.display.set_icon(icon)

player_img = pygame.image.load("assets/bowl.png")
player_x = 0
player_y = 350
player_x_change = 0
player_score = 0
def score(score_minus):
    player_score -= score_minus

clock = pygame.time.Clock()
fps = 480

def player(x,y):
    screen.blit(player_img, (player_x, player_y))

class Apple:
    apples_made = 0
    def __init__(self, apple_x = 0, apple_y = 0, img = "assets/Apple.png"):

        self.img = pygame.image.load(img) 
        self.apple_x = random.randint(0,700)
        self.apple_y = random.randint(-1200,-100)
        if player_score >= 5:
            self.apple_y_change = 0.5
        elif player_score >= 10:
            self.apple_y_change = 0.6
        else:
            self.apple_y_change = 0.4
    def get_apple_x(self):
        return self.apple_x

    def get_apple_y(self):
        return self.apple_y

    # Setter methods
    def set_apple_x(self, x):
        self.apple_x = x

    def set_apple_y(self, y):
        self.apple_y = y
    def __eq__(self, other):
        if self.apple_x == other.apple_x:
            self.apple_x =+ 1

class BadApple:
    bad_apple_made = 0
    def __init__(self, bad_x = 0, bad_y = 0, img = "assets/badapple.png"):
        self.img = pygame.image.load(img)
        self.bad_x = random.randint(0,700)
        self.bad_y = random.randint(-1200,-100)
        if player_score >= 5:
            self.bad_y_change = 0.5
        elif player_score >= 10:
            self.bad_y_change = 0.6
        else:
            self.bad_y_change = 0.4
    def __eq__(self, other):
        if self.bad_x== other.bad_x:
            self.bad_x =+ 1
    def __repr__(self):
        return f"Bad Apple at ({bad_apples[i].bad_x}, {bad_apples[i].bad_y})"


num_of_apples = 3
apples = [Apple() for i in range(num_of_apples)]

def apple(x,y,i): ## blit/spawn apples
    screen.blit(apples[i].img, (x,y))


num_of_bad = 1
bad_apples = [BadApple() for i in range(num_of_bad)]

def badApple(x,y,i): ## blit/spawn bad apples
    screen.blit(bad_apples[i].img, (x,y)) 

def is_collision(apple_x, apple_y, player_x, player_y): ## define collision
    distance = math.sqrt(math.pow(round(apple_x)- player_x, 2) + math.pow(apple_y - player_y, 2))
    if distance <= 100: 
        return True
    else:
        return False
    
def bad_collision(bad_x, bad_y, player_x, player_y):
    distance = math.sqrt(math.pow(round(bad_x)- player_x, 2) + math.pow(bad_y - player_y, 2))
    if distance <= 100: 
        return True
    else:
        return False
    
font = pygame.font.SysFont("Arial", 30)
def game_over():
    end_text = font.render(f"GAME OVER", True, (255, 0 ,0))
    screen.blit(end_text,(415, 300))

running = True
while running == True:

    screen.fill((255,255,255))
    #screen.blit(background, (0,0))
    text = font.render(f"Score: {int(player_score)}", True, (0, 0, 0))
    screen.blit(text, (10, 10))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                player_x_change = -1   
            if event.key == pygame.K_d and player_x < 700:
                player_x_change = 1
                
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_a or pygame.K_d:
                player_x_change = 0

    player_x += player_x_change ##simple movement
    if player_x <= 0:
        player_x = 0
    elif player_x >= 736:
        player_x = 736


    for i in range(num_of_apples):
        apples[i].apple_y = apples[i].apple_y + apples[i].apple_y_change # makes apples move down
        apple(apples[i].apple_x, apples[i].apple_y, i) # bliting the apple

    for i in range(num_of_bad):
        bad_apples[i].bad_y = bad_apples[i].bad_y + bad_apples[i].bad_y_change # makes  bad apples move down
        badApple(bad_apples[i].bad_x, bad_apples[i].bad_y, i) # bliting the apple
    
        collision = is_collision(apples[i].apple_x, apples[i].apple_y, player_x, player_y) ## makes colision a true or false statement
        if collision:                                                                      
            player_score += 1
            del apples[i] 
            apples.append(Apple())

        if apples[i].apple_y >= 600:
            player_score -= 2
            del apples[i] 
            apples.append(Apple())


        badCollision = bad_collision(bad_apples[i].bad_x, bad_apples[i].bad_y, player_x, player_y) ##copy the normal collision and make a bad collision
        if badCollision:
            player_score -= 1
            apples.remove(apple)
            apples.append(Apple())
            ##del bad_apples[i] 
            ##bad_apples.append(BadApple())
        if bad_apples[i].bad_y >= 600: # removes when underneath screen
            del bad_apples[i] 
            bad_apples.append(BadApple())

        

    player(player_x,player_y)
    print(player_x)
    if player_score <= -1:
        game_over()
        player_y = -1000

    pygame.display.update()
    clock.tick(fps)
    
