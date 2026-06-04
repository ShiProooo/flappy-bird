import pygame
from pygame.locals import*
import random

pygame.init()

screen_width = 864
screen_height = 880

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('flappy bird')

clock = pygame.time.Clock()
fps = 60

font = pygame.font.SysFont('Bauhaus 93', 60)
small_font = pygame.font.SysFont('Bauhaus 93', 40)
white = (255, 255, 255)
orange = (255, 140, 0)
brown = (100, 60, 20)
tan = (210, 180, 140)
dark_brown = (139, 90, 43)
#khai bao cac bien
ground_scroll = 0
scroll_speed = 4
pipe_gap = 150
pipe_frequency = 1500
last_pipe = pygame.time.get_ticks() - pipe_frequency
flying = False
game_over = False
score = 0
best_score = 0
pass_pipe = False

bg = pygame.image.load('C:\\Users\\Admin\\Documents\\python\\flappy bird\\bg.png')
ground = pygame.image.load('C:\\Users\\Admin\\Documents\\python\\flappy bird\\ground.png')
button_img = pygame.image.load('C:\\Users\\Admin\\Documents\\python\\flappy bird\\restart.png')

def draw_text(text, font, text_col, x, y):
    img = font.render(text, True, text_col)
    screen.blit(img, (x, y))

def draw_game_over():
    # chu GAME OVER
    draw_text('GAME OVER', font, orange, screen_width//2 - 170, screen_height//2 - 220)
    # bang diem
    panel = pygame.Rect(screen_width//2 - 160, screen_height//2 - 150, 320, 180)
    pygame.draw.rect(screen, tan, panel, border_radius=10)
    pygame.draw.rect(screen, dark_brown, panel, 4, border_radius=10)
    # score va best
    draw_text('SCORE', small_font, brown, screen_width//2 - 140, screen_height//2 - 130)
    draw_text(str(score), font, white, screen_width//2 + 60, screen_height//2 - 135)
    draw_text('BEST', small_font, brown, screen_width//2 - 140, screen_height//2 - 60)
    draw_text(str(best_score), font, white, screen_width//2 + 60, screen_height//2 - 65)

def reset_game():
    pipe_group.empty()
    flappy.rect.x = 100
    flappy.rect.y = int(screen_height/2)
    flappy.vel = 0
    flappy.clicked = True
    score = 0
    return score
#tao class bird
class bird(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.images = []
        self.index = 0
        self.counter = 0
        for num in range(1, 4):
            img = pygame.image.load(f'C:\\Users\\Admin\\Documents\\python\\flappy bird\\bird{num}.png')
            self.images.append(img)
        self.image = self.images[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = [x, y]
        self.vel = 0
        self.clicked = False
    #ham update de cap nhat trang thai cua bird
    def update(self):
        if flying == True:
            self.vel += 0.5
            if self.vel > 8:
                self.vel = 8
            if self.rect.bottom < 768:
                self.rect.y += int(self.vel)
        if game_over == False:
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                self.vel = -8
            if pygame.mouse.get_pressed()[0] == 0:
                self.clicked = False
            #cap nhat animation cua bird
            self.counter += 1
            flap_cooldown = 5
            if self.counter > flap_cooldown:
                self.counter = 0
                self.index += 1
                if self.index >= len(self.images):
                    self.index = 0
                self.image = self.images[self.index]
            
            self.image = pygame.transform.rotate(self.images[self.index],self.vel * -3 )
        else:
            self.image = pygame.transform.rotate(self.images[self.index], -90 )
#tao class pipe
class pipe(pygame.sprite.Sprite):
    def __init__(self, x, y,position):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load('C:\\Users\\Admin\\Documents\\python\\flappy bird\\pipe.png')
        self.rect = self.image.get_rect()
        if position == 1:
            self.image = pygame.transform.flip(self.image, False, True)
            self.rect.bottomleft = [x, y - int(pipe_gap/2)]
        if position == -1:
            self.rect.topleft = [x, y + int(pipe_gap/2)]
    def update(self):
        self.rect.x -= scroll_speed
        if self.rect.right < 0:
            self.kill()
class Button():
    def __init__(self,x,y,image):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x,y)
    def draw(self):
        action = False
        pos = pygame.mouse.get_pos()
        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1:
                action = True
        screen.blit(self.image, (self.rect.x, self.rect.y))
        return action
#tao cac nhom sprite 
bird_group = pygame.sprite.Group()
pipe_group = pygame.sprite.Group()
flappy = bird(100, int(screen_height/2))
bird_group.add(flappy)
button = Button(screen_width//2 - 50, screen_height//2 + 50, button_img)




run = True
while run:

    clock.tick(fps)

    screen.blit(bg, (0, 0))
    bird_group.draw(screen)
    bird_group.update()
    pipe_group.draw(screen)

    screen.blit(ground, (ground_scroll, 760))

    #kiem tra bird vuot qua pipe chua va tang diem
    if len(pipe_group) > 0:
        if bird_group.sprites()[0].rect.left > pipe_group.sprites()[0].rect.left\
            and bird_group.sprites()[0].rect.right < pipe_group.sprites()[0].rect.right\
            and pass_pipe == False:
            pass_pipe = True
        if pass_pipe == True:
            if bird_group.sprites()[0].rect.left > pipe_group.sprites()[0].rect.right:
                score += 1
                pass_pipe = False
    #ve diem
    draw_text(str(score), font, white, int(screen_width/2), 20)
    #kiem tra va cham
    if pygame.sprite.groupcollide(bird_group, pipe_group, False, False) or flappy.rect.top <= 0:
        if game_over == False:
            if score > best_score:
                best_score = score
        game_over = True
    if flappy.rect.bottom >= 760:
        if game_over == False:
            if score > best_score:
                best_score = score
        flying = False
        game_over = True

    #khien pipe chay va tao moi pipe sau 1500ms
    if game_over == False and flying == True:

        time_now = pygame.time.get_ticks()
        if time_now - last_pipe > pipe_frequency:
            pip_height = random.randint(-100, 100)
            btm_pipe = pipe(int(screen_width), int(screen_height/2) + pip_height, -1)
            top_pipe = pipe(int(screen_width), int(screen_height/2) + pip_height, 1)
            pipe_group.add(btm_pipe)
            pipe_group.add(top_pipe)
            last_pipe = time_now    

        #khien mat dat chay
        ground_scroll -= scroll_speed
        if abs(ground_scroll) > 35:
            ground_scroll = 0
    
        pipe_group.update()
    
    if game_over == True:
        draw_game_over()
        if button.draw() == True:
            game_over = False
            flying = False
            score = reset_game()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN and flying == False and game_over == False:
            flying = True
    pygame.display.update()
pygame.quit()