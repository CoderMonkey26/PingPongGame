from pygame import *
from pygame import display, transform, image, time, event
import pygame


win_width = 700
win_height = 500


window = display.set_mode((win_width, win_height))
display.set_caption('Ping Pong')
background = transform.scale(image.load('./img/sky.jpg'), (win_width, win_height))

font.init()
font1 = font.SysFont('Arial', 100)

clock = time.Clock()
FPS = 60

class GameSprite(pygame.sprite.Sprite):
    def __init__(self, photo, x, y, speed, size_x, size_y):
        super().__init__()
        self.image = transform.scale(image.load(photo), (size_x, size_y))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update_left(self):
        '''Makes the sprite move ''' 
        keys_pressed = key.get_pressed()
        if keys_pressed[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys_pressed[K_s] and self.rect.y < 400:
            self.rect.y += self.speed

    def update_right(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys_pressed[K_DOWN] and self.rect.y < 400:
            self.rect.y += self.speed


        
class Ball(GameSprite):
    def update(self):
        if self.rect.x < 5 or self.rect.x > 695:
            global finish
            finish = True
            

        
        

player1 = Player('./img/Racket.png', 50, 100, 5, 20, 100)
player2 = Player('./img/Racket.png', 650, 100, 5, 20, 100)
ball = Ball('./img/Ball.png', 350, 250, 5, 30, 30)


game = True
finish = False
speed_x = 3
speed_y = 3


while game:
    for e in event.get():
        if e.type == QUIT:
            game = False


    window.blit(background, (0, 0))
    player1.reset()
    player1.update_left()
    player2.reset()
    player2.update_right()
    ball.reset()
    ball.update()

    if finish == True:
        def_text = font1.render('DEFEAT', 1, (252, 3, 3))
        window.blit(def_text, (200, 200))

    if finish != True:
        ball.rect.x += speed_x
        ball.rect.y += speed_y

    if ball.rect.y > win_height - 50 or ball.rect.y < 0:
        speed_y *= -1
    
    if sprite.collide_rect(player1, ball) or sprite.collide_rect(player2, ball):
        speed_x *= -1



    display.update()
    clock.tick(FPS)

def_text = font1.render('DEFEAT', 1, (252, 3, 3))
window.blit(def_text, (200, 200))