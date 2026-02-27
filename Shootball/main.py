import pygame
from random import *
from time import *
pygame.init()
window = pygame.display.set_mode((500,500))
lightBlue = (73,138,212)
window.fill(lightBlue)
yellow = (255,255,0)
red = (255,0,0)
green = (0,255,0)
black = (0,0,0)
timer = pygame.time.Clock()
game = True
class Area():
    def __init__(self, x=0, y=0, width=10, height=10, color=yellow):
        self.rect = pygame.Rect(x, y, width, height)
        self.fill_color = color
    def changeColor(self,new_color):
        self.fill_color = new_color
    def fill(self,):
        pygame.draw.rect(window, self.fill_color, self.rect)
class Label(Area):
    def set_text(self, text, fsize=12, text_color=black):
        self.text = text
        self.image = pygame.font.SysFont("Arial", fsize).render(text, True, text_color)
    def draw(self, shift_x=10, shift_y=30):
        self.fill()
        window.blit(self.image, (self.rect.x + shift_x, self.rect.y + shift_y))
class Picture(Area):
    def __init__(self, filename,x=0, y=0, width=10, height=10, color=yellow,):
        super().__init__(x, y, width, height, color)
        self.image = pygame.image.load(filename)
    def draw(self):
        window.blit(self.image, (self.rect.x,self.rect.y))
bg = Picture("baground.png",0,0,500,500)
ball = Picture("ball.png",250,350,50,50)
speedx = 3
speedy = -3
platform = Picture("platform.png",250,400,99,25)
amount = 10
speedp = 3
x = 0
y = 0
enemys = []
for j in range(3):
    x = j * 25
    for i in range(amount):
        enemy = Picture("enemy.png",x,y,50,49)
        x += 50
        enemys.append(enemy)
    y += 50
    amount -= 1
move_right= False
move_left = False
game_over = False
hp = 3
while game:
    if not game_over:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                    move_right = True
                elif event.key == pygame.K_a or event.key == pygame.K_LEFT:
                    move_left = True
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_d or event.key == pygame.K_RIGHT:
                    move_right = False
                elif event.key == pygame.K_a or event.key == pygame.K_LEFT:
                    move_left = False
        if move_right:
            platform.rect.x += speedp
        if move_left:
            platform.rect.x -= speedp
        bg.draw() 
        ball.rect.x += speedx
        ball.rect.y += speedy
        ball.draw()
        if ball.rect.x >= 450:
            speedx *= -1
        if ball.rect.x <= 0:
            speedx *= -1
        if ball.rect.y <= 0:
            speedy *= -1
        if ball.rect.colliderect(platform.rect):
            speedy *= -1
        for enemy in enemys:
            enemy.draw()
            if ball.rect.colliderect(enemy.rect):
                speedy *= -1
                enemys.remove(enemy)  
        if ball.rect.y > platform.rect.y + 20:
            hp -= 1
            if hp <= 0:
                end_text = Label(150,150,0,0)
                end_text.set_text("Game Over",60,red)
                end_text.draw()
                game_over = True
            
        platform.draw()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game = False
    pygame.display.update()
    timer.tick(60)