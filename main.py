import pygame as pg
from pygame.math import Vector2
import sys
import pickle
import random as r

class SNAKE:
    def __init__(self):
        self.body = [Vector2(5,10),Vector2(4,10),Vector2(3,10)]
        self.direction = Vector2(0,0)
        self.new_block = False
        self.key_pressed_recently = False
        self.last_key_press_time = 0

        self.head_up = pg.image.load('Graphics/head_up.png').convert_alpha()
        self.head_down = pg.image.load('Graphics/head_down.png').convert_alpha()
        self.head_right = pg.image.load('Graphics/head_right.png').convert_alpha()
        self.head_left = pg.image.load('Graphics/head_left.png').convert_alpha()
		
        self.tail_up = pg.image.load('Graphics/tail_up.png').convert_alpha()
        self.tail_down = pg.image.load('Graphics/tail_down.png').convert_alpha()
        self.tail_right = pg.image.load('Graphics/tail_right.png').convert_alpha()
        self.tail_left = pg.image.load('Graphics/tail_left.png').convert_alpha()

        self.body_vertical = pg.image.load('Graphics/body_vertical.png').convert_alpha()
        self.body_horizontal = pg.image.load('Graphics/body_horizontal.png').convert_alpha()

        self.body_tr = pg.image.load('Graphics/body_tr.png').convert_alpha()
        self.body_tl = pg.image.load('Graphics/body_tl.png').convert_alpha()
        self.body_br = pg.image.load('Graphics/body_br.png').convert_alpha()
        self.body_bl = pg.image.load('Graphics/body_bl.png').convert_alpha()
        self.sound = pg.mixer.Sound('Sound/crunch.wav') if sound_enabled else None
        self.fruit = FRUIT()

    def draw_snake(self):
        self.update_head()
        self.update_tail()

        for index,block in enumerate(self.body):
            x_pos = int(block.x*cell_size)
            y_pos = int(block.y*cell_size)
            block_rect = pg.Rect(x_pos,y_pos,cell_size,cell_size)
            #pg.draw.rect(screen,(0,0,0),block_rect)
            if index == 0:
                screen.blit(self.head,block_rect)
            elif index == len(self.body)-1:
                screen.blit(self.tail,block_rect)
            else:
                previous_block = self.body[index + 1] - block
                next_block = self.body[index - 1] - block
                if previous_block.y == next_block.y:
                    screen.blit(self.body_horizontal,block_rect)
                elif previous_block.x == next_block.x:
                    screen.blit(self.body_vertical,block_rect)
                else:
                    if previous_block.x == -1 and next_block.y == -1 or previous_block.y == -1 and next_block.x == -1:
                        screen.blit(self.body_tl,block_rect)
                    elif previous_block.x == -1 and next_block.y == 1 or previous_block.y == 1 and next_block.x == -1:
                        screen.blit(self.body_bl,block_rect)
                    elif previous_block.x == 1 and next_block.y == -1 or previous_block.y == -1 and next_block.x == 1:
                        screen.blit(self.body_tr,block_rect)
                    elif previous_block.x == 1 and next_block.y == 1 or previous_block.y == 1 and next_block.x == 1:
                        screen.blit(self.body_br,block_rect)

    def update_head(self):
        head_relation = self.body[1] - self.body[0]
        if head_relation == Vector2(-1,0): self.head = self.head_right
        elif head_relation == Vector2(1,0): self.head = self.head_left
        elif head_relation == Vector2(0,-1): self.head = self.head_down
        elif head_relation == Vector2(0,1): self.head = self.head_up

    def update_tail(self):
        tail_relation = self.body[-2] - self.body[-1]
        if tail_relation == Vector2(1,0): self.tail = self.tail_left
        elif tail_relation == Vector2(-1,0): self.tail = self.tail_right
        elif tail_relation == Vector2(0,1): self.tail = self.tail_up
        elif tail_relation == Vector2(0,-1): self.tail = self.tail_down

    def move_snake(self):
        if self.new_block == True:
            body_copy = self.body[:]
            body_copy.insert(0,body_copy[0] + self.direction)
            self.body = body_copy[:]
            self.new_block = False
        else:
            body_copy = self.body[:-1]
            body_copy.insert(0,body_copy[0] + self.direction)
            self.body = body_copy[:]

    def auto_move_snake(self):
        global startgame
        head_x, head_y = self.body[0].x, self.body[0].y
        fruit_x, fruit_y = fruit.position.x, fruit.position.y

        current_direction = self.direction

        if head_x < fruit_x and current_direction != Vector2(1, 0) and self.body[1].x <= head_x:
            self.direction = Vector2(1, 0)
        elif head_x > fruit_x and current_direction != Vector2(-1, 0) and self.body[1].x >= head_x:
            self.direction = Vector2(-1, 0)
        elif head_y < fruit_y and current_direction != Vector2(0, 1) and self.body[1].y <= head_y:
            self.direction = Vector2(0, 1)
        elif head_y > fruit_y and current_direction != Vector2(0, -1) and self.body[1].y >= head_y:
            self.direction = Vector2(0, -1)

        if self.direction == -current_direction:
            if current_direction.y == 0:
                if 0 <= head_y + 1 < cell_number and Vector2(head_x, head_y + 1) not in self.body:
                    self.direction = Vector2(0, 1)
                elif 0 <= head_x + 1 < cell_number and Vector2(head_x + 1, head_y) not in self.body:
                    self.direction = Vector2(1, 0)
            else:
                if 0 <= head_x + 1 < cell_number and Vector2(head_x + 1, head_y) not in self.body:
                    self.direction = Vector2(1, 0)
                elif 0 <= head_y + 1 < cell_number and Vector2(head_x, head_y + 1) not in self.body:
                    self.direction = Vector2(0, 1)

        if self.new_block:
            body_copy = self.body[:]
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy[:]
            self.new_block = False
        else:
            body_copy = self.body[:-1]
            body_copy.insert(0, body_copy[0] + self.direction)
            self.body = body_copy[:]

        if not 0 <= self.body[0].x < cell_number or not 0 <= self.body[0].y < cell_number:
            self.reset()
            main_game.game_oversc()
            startgame = False
            fruit.randomize()

        if self.body[0] == fruit.position:
            self.play_crunch()
            self.reset()
            main_game.game_oversc()
            startgame = False
            fruit.randomize()

    def add_block(self):
        self.new_block = True

    def reset(self):
        self.body = [Vector2(5,10),Vector2(4,10),Vector2(3,10)]
        self.direction = Vector2(0,0)
    
    def play_crunch(self):
        if sound_enabled:
            self.sound.play()

class FRUIT:
    def __init__(self):
        self.randomize()
        self.move_fruit()
    
    def draw_apple(self):
        fruit_rect = pg.Rect(int(self.position.x*cell_size),int(self.position.y*cell_size),cell_size,cell_size)
        Orchid_rect = Orchid.get_rect(center = (fruit_rect.centerx,fruit_rect.centery))
        screen.blit(Orchid,Orchid_rect)

    def randomize(self):
        self.x = r.randint(0,cell_number - 1)
        self.y = r.randint(0,cell_number - 1)
        self.position = Vector2(self.x,self.y)

    def move_fruit(self):
        self.right = Vector2(1,0)
        self.left = Vector2(-1,0)
        self.up = Vector2(0,-1)
        self.down = Vector2(0,1)

class Game1:
    def __init__(self):
        self.snake = SNAKE()
        self.fruit = FRUIT()
        self.high_score()
        self.high_score2()

    def draw(self):
        self.draw_grass()        
        self.snake.draw_snake()
        if self.fruit.position not in self.snake.body:
            self.fruit.draw_apple()
        else: self.fruit.randomize()
        self.draw_score()
  
    def draw_grass(self):
        grass_color = (0,0,0)
        for row in range(cell_number):
            if row%2 == 0:
                for col in range(cell_number):
                    if col%2 == 0:
                        grass_rect = pg.Rect(col*cell_size,row*cell_size,cell_size,cell_size)
                        pg.draw.rect(screen,grass_color,grass_rect)
            else:
                for col in range(cell_number):
                    if col%2 != 0:
                        grass_rect = pg.Rect(col*cell_size,row*cell_size,cell_size,cell_size)
                        pg.draw.rect(screen,grass_color,grass_rect)

    def update(self):
        self.snake.move_snake()
        self.check_collisions()
        self.check_wall()
        self.high_score()

    def check_collisions(self):
        global score,fruitrand
        if self.snake.body[0] == self.fruit.position:
            if game_over:
                self.fruit.randomize()
            self.snake.new_block = True
            self.snake.play_crunch()
            score += 1
        if self.snake.body[0] in self.snake.body[1:]:
            if game_over:
                self.fruit.randomize()
            self.game_oversc()
        
    def check_wall(self):
        global fruitrand
        if not 0 <= self.snake.body[0].x < cell_number or not 0 <= self.snake.body[0].y < cell_number:
            if game_over:
                self.fruit.randomize()
            self.game_oversc()

    def game_oversc(self):
        global game_over,fruitrand, startgame
        global score, secondscore
        self.snake.reset()
        score = 0
        secondscore = 0
        startgame = False
        game_over = False


    def reset_game(self):
        Reset_text = str("Press arrow keys to Start")
        Reset_surface = Reset_font.render(Reset_text,True,(255,255,255))
        Reset_rect = Reset_surface.get_rect(midtop = (400,600))
        screen.blit(Reset_surface,Reset_rect)
        Escape_text = str("Press Escape to go Home")
        Escape_surface = Reset_font.render(Escape_text,True,(255,255,255))
        Escape_rect = Escape_surface.get_rect(midtop = (400,670))
        screen.blit(Escape_surface,Escape_rect)

    def draw_score(self):
        global score
        score_text = str(score)
        score_surface = score_font.render(score_text,True,(56,74,12))
        score_x = int(cell_size * cell_number - 60)
        score_y = int(cell_size * cell_number - 40)
        score_rect = score_surface.get_rect(center = ((score_x+10),score_y))
        highscore_text = str(f'Highscore: {self.highscore}')
        highscore_surface = highscore_font.render(highscore_text,True,(155,155,155))
        highscore_rect = highscore_surface.get_rect(topright = (790,0))
        Orchid_rect = Orchid.get_rect(midright = (score_rect.left-10,score_rect.centery))
        bg_rect = pg.Rect(Orchid_rect.left-6,Orchid_rect.top-4,Orchid_rect.width + score_rect.width + 25,Orchid_rect.height+7)
        pg.draw.rect(screen,(0,155,0),bg_rect)
        screen.blit(score_surface,score_rect)
        screen.blit(Orchid,Orchid_rect)
        screen.blit(highscore_surface,highscore_rect)
        pg.draw.rect(screen,(7,21,36),bg_rect,2)

    def high_score(self):
        global score
        highfile = open('Highscore.bin','rb')
        highfile2 = pickle.load(highfile)
        self.highscore = highfile2['HighScore']
        if score > self.highscore:
            self.highscore = score
            highdict = {'HighScore':self.highscore}
            highfilewrite = open('Highscore.bin','wb+')
            pickle.dump(highdict,highfilewrite)

    def high_score2(self):
        global secondscore
        highfile3 = open('Highscore2.bin','rb')
        highdict2 = {'Highscore2' :20}
        highfile4 = pickle.load(highfile3)
        self.highscore2 = highfile4['HighScore2']
        if secondscore > self.highscore2:
            self.highscore2 = secondscore
            highdict2 = {'HighScore2':self.highscore2}
            highfilewrite2 = open('Highscore2.bin','wb')
            pickle.dump(highdict2,highfilewrite2)

    def draw_second_score(self):
        global secondscore
        score_text = str(secondscore)
        score_surface = score_font.render(score_text,True,(56,74,12))
        score_x = int(cell_size * cell_number - 60)
        score_y = int(cell_size * cell_number - 40)
        score_rect = score_surface.get_rect(center = ((score_x+10),score_y))
        highscore_text = str(f'Highscore: {self.highscore2}')
        highscore_surface = highscore_font.render(highscore_text,True,(155,155,155))
        highscore_rect = highscore_surface.get_rect(topright = (790,0))
        Orchid_rect = Orchid.get_rect(midright = (score_rect.left-10,score_rect.centery))
        bg_rect = pg.Rect(Orchid_rect.left-6,Orchid_rect.top-4,Orchid_rect.width + score_rect.width + 25,Orchid_rect.height+7)
        pg.draw.rect(screen,(0,155,0),bg_rect)
        screen.blit(score_surface,score_rect)
        screen.blit(Orchid,Orchid_rect)
        screen.blit(highscore_surface,highscore_rect)
        pg.draw.rect(screen,(7,21,36),bg_rect,2)

class MAIN:
    def Opening(self):
        screen.fill((16,0,10))
        Opening_text = str("Press 'Spacebar' to start")
        logo_rect = logo.get_rect(center = (400,300))
        screen.blit(logo,logo_rect)
        Opening_surface = Opening_font.render(Opening_text,True,(255,255,255))
        Opening_rect = Opening_surface.get_rect(midtop = (logo_rect.midbottom + Vector2(0,75)))
        screen.blit(Opening_surface,Opening_rect)

    def Char_selection(self):
        screen.fill((16,0,10))
        Char_Text = str("Choose your Character")
        Char_Text_surf = Opening_font.render(Char_Text,True,(255,255,255))
        Char_Text_rect = Char_Text_surf.get_rect(midtop = (((cell_size*cell_number)/2),75))
        screen.blit(Char_Text_surf,Char_Text_rect)
        anacrect = anacres.get_rect(midright = ((((cell_number*cell_size)/2)-12.5),((cell_number*cell_size)/2)-25))
        screen.blit(anacres,anacrect)
        orcrect = orcres.get_rect(midleft = ((((cell_number*cell_size)/2)+12.5),((cell_number*cell_size)/2)-25))
        screen.blit(orcres,orcrect)
        seltext = str("Use Arrow Keys to Select")
        seltext_surf = Opening_font.render(seltext,True,(255,255,255))
        seltext_rect = seltext_surf.get_rect(midbottom = (((cell_size*cell_number)/2),685))
        screen.blit(seltext_surf,seltext_rect)
        enttext = str("Press Escape to Return")
        enttext_surf = Opening_font.render(enttext,True,(255,255,255))
        enttext_rect = enttext_surf.get_rect(midbottom = (((cell_size*cell_number)/2),755))
        screen.blit(enttext_surf,enttext_rect)

    def anachar_selted(self):
        screen.fill((16,0,10))
        Char_Text = str("Play as Anaconda")
        Char_Text_surf = Opening_font.render(Char_Text,True,(255,255,255))
        Char_Text_rect = Char_Text_surf.get_rect(midtop = (((cell_size*cell_number)/2),75))
        screen.blit(Char_Text_surf,Char_Text_rect)
        anacreselrect = anacresel.get_rect(midright = ((((cell_number*cell_size)/2)+37),((cell_number*cell_size)/2)-25))
        screen.blit(anacresel,anacreselrect)
        orcrect = orcres.get_rect(midleft = ((((cell_number*cell_size)/2)+40),((cell_number*cell_size)/2)-25))
        screen.blit(orcres,orcrect)
        seltext = str("Use Arrow Keys to Select")
        seltext_surf = Opening_font.render(seltext,True,(255,255,255))
        seltext_rect = seltext_surf.get_rect(midbottom = (((cell_size*cell_number)/2),685))
        screen.blit(seltext_surf,seltext_rect)
        enttext = str("Press Spacebar to Choose")
        enttext_surf = Opening_font.render(enttext,True,(255,255,255))
        enttext_rect = enttext_surf.get_rect(midbottom = (((cell_size*cell_number)/2),755))
        screen.blit(enttext_surf,enttext_rect)

    def orchar_selted(self):
        screen.fill((16,0,10))
        Char_Text = str("Play as Orchid")
        Char_Text_surf = Opening_font.render(Char_Text,True,(255,255,255))
        Char_Text_rect = Char_Text_surf.get_rect(midtop = (((cell_size*cell_number)/2),75))
        screen.blit(Char_Text_surf,Char_Text_rect)
        anacrect = anacres.get_rect(midright = ((((cell_number*cell_size)/2)-40),((cell_number*cell_size)/2)-25))
        screen.blit(anacres,anacrect)
        orcselrect = orcresel.get_rect(midleft = ((((cell_number*cell_size)/2)-35),((cell_number*cell_size)/2)-25))
        screen.blit(orcresel,orcselrect)
        seltext = str("Use Arrow Keys to Select")
        seltext_surf = Opening_font.render(seltext,True,(255,255,255))
        seltext_rect = seltext_surf.get_rect(midbottom = (((cell_size*cell_number)/2),685))
        screen.blit(seltext_surf,seltext_rect)
        enttext = str("Press Spacebar to Choose")
        enttext_surf = Opening_font.render(enttext,True,(255,255,255))
        enttext_rect = enttext_surf.get_rect(midbottom = (((cell_size*cell_number)/2),755))
        screen.blit(enttext_surf,enttext_rect)

    def back(self):
        if backglow: backsmall = pg.transform.scale_by(back,0.09)
        else: backsmall = pg.transform.scale_by(back,0.07)
        backrect = backsmall.get_rect(topleft = (0,0))
        if char_selection or glow1 or glow2 or game1 or game2:
            screen.blit(backsmall,backrect)

    def exit(self):
        if exitglow: exitsmall = pg.transform.scale_by(exit,0.09)
        else: exitsmall = pg.transform.scale_by(exit,0.07)
        exit_rect = exitsmall.get_rect(topleft = (0,0))
        if game_opening: screen.blit(exitsmall,exit_rect)

pg.mixer.pre_init(44100,-16,2,512)
pg.init()
try:
    pg.mixer.init()
except Exception as e:
    print("⚠️ Audio disabled:", e)
sound_enabled = pg.mixer.get_init() is not None
Opening_font = pg.font.Font('Font/SerpensRegular-7MGE.ttf',90)
Reset_font = pg.font.Font('Font/SerpensRegular-7MGE.ttf',90)
score_font = pg.font.Font('Font/PoetsenOne-Regular.ttf',25)
highscore_font = pg.font.Font('Font/PoetsenOne-Regular.ttf',25)
game_over = False
mousetrig = False
backglow = False
exitglow = False
score = 0
secondscore = 0
cell_size = 40
cell_number = 20
screen = pg.display.set_mode((cell_number*cell_size,cell_size*cell_number))
clock = pg.time.Clock()
Blood_Orchid = pg.image.load('Graphics/Blood Orchid.png').convert_alpha()
Orchid = pg.transform.scale_by(Blood_Orchid,0.2)
logo = pg.image.load('Graphics/icon.jpg').convert_alpha()
back = pg.image.load('Graphics/back.png').convert_alpha()
exit = pg.image.load('Graphics/exit.jpeg').convert_alpha()
orchidchar = pg.image.load('Graphics/orchidchar.png').convert_alpha()
orcres = pg.transform.scale_by(orchidchar,0.35)
orcresel = pg.transform.scale_by(orchidchar,0.42)
anachar = pg.image.load('Graphics/anachar.png').convert_alpha()
anacres = pg.transform.scale_by(anachar,0.35)
anacresel = pg.transform.scale_by(anachar,0.42)
fruit = FRUIT()
snake = SNAKE()
SCREEN_UPDATE = pg.USEREVENT
pg.time.set_timer(SCREEN_UPDATE,150)
SNAKEUPDATE = pg.USEREVENT+1
pg.time.set_timer(SNAKEUPDATE,200)
SECONDSCORE = pg.USEREVENT+2
pg.time.set_timer(SECONDSCORE,400)
GROWSNAKE = pg.USEREVENT+3
pg.time.set_timer(GROWSNAKE,2000)
MOUSETIME = pg.USEREVENT+4
pg.time.set_timer(MOUSETIME,1000)
pg.display.set_icon(logo)
pg.display.set_caption('Anaconda - The Legacy Returns')
game_opening = True
KEY_PRESS_INTERVAL = 75
Yourscore = score
char_selection = False
startgame = False
intro = True
game1 = False
game2 = False
glow1 = False
glow2 = False
glow = glow1 and glow2
fruitrand = False
main = MAIN()
main_game = Game1()

while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()
        if event.type == SCREEN_UPDATE:
            if game1: main_game.update()
        if event.type == SNAKEUPDATE and startgame:
            snake.auto_move_snake()
        if event.type == SECONDSCORE and startgame:
            secondscore+=5
        if event.type == GROWSNAKE and startgame:
            snake.add_block()
        if event.type == MOUSETIME:
            mousetrig = True
        if event.type == pg.KEYDOWN:
            if game_opening:
                if event.key == pg.K_SPACE:
                    game_opening = False
                    char_selection = True
                if event.key == pg.K_ESCAPE:
                    pg.quit()
                    sys.exit()
            if not game_opening and char_selection or glow:
                if event.key == pg.K_RIGHT:
                    glow2 = True
                    glow1 = False
                if event.key == pg.K_LEFT:
                    glow1 = True
                    glow2 = False

            if event.key == pg.K_ESCAPE or event.key == pg.K_BACKSPACE:
                if glow1 or glow2:
                    char_selection = True
                    glow1 = False
                    glow2 = False
                elif char_selection:
                    game_opening = True
                    char_selection = False
                elif game2 and not startgame:
                    game2 = False
                    char_selection = True
                elif game1 and not game_over:
                    game1 = False
                    char_selection = True
            if event.key == pg.K_SPACE:
                if glow1: game1 = True; game2 = False; glow1 = False; char_selection = False; game_opening = False
                if glow2: game2 = True; game1 = False; glow2 = False; char_selection = False; game_opening = False
            if game1:
                if not main_game.snake.key_pressed_recently:
                    main_game.snake.key_pressed_recently = True
                    main_game.snake.last_key_press_time = pg.time.get_ticks()
                    game_over = True
                    if event.key == pg.K_UP:
                        if main_game.snake.direction != Vector2(0,1):
                            main_game.snake.direction = Vector2(0,-1)
                    if event.key == pg.K_DOWN:
                        if main_game.snake.direction != Vector2(0,-1):
                            main_game.snake.direction = Vector2(0,1)
                    if event.key == pg.K_RIGHT:
                        if main_game.snake.direction != Vector2(-1,0):
                            main_game.snake.direction = Vector2(1,0)
                    if event.key == pg.K_LEFT:
                        if main_game.snake.direction != Vector2(1,0):
                            main_game.snake.direction = Vector2(-1,0)
            if game2:
                keys = pg.key.get_pressed()
                if keys[pg.K_LEFT] and fruit.position.x > 0:
                    fruit.position += fruit.left
                if keys[pg.K_RIGHT] and fruit.position.x < (cell_number - 1):
                    fruit.position += fruit.right
                if keys[pg.K_UP] and fruit.position.y > 0:
                    fruit.position += fruit.up
                if keys[pg.K_DOWN] and fruit.position.y < (cell_number - 1):
                    fruit.position += fruit.down
                if event.type == pg.KEYDOWN:
                    if event.key == pg.K_RIGHT or event.key == pg.K_LEFT or event.key == pg.K_UP or event.key == pg.K_DOWN:
                        startgame = True
                        game_over = True

    if event.type == pg.MOUSEMOTION or event.type == pg.MOUSEBUTTONDOWN:
        anacrect = anacres.get_rect(midright = ((((cell_number*cell_size)/2)-12.5),((cell_number*cell_size)/2)-25))
        orcrect = orcres.get_rect(midleft = ((((cell_number*cell_size)/2)+12.5),((cell_number*cell_size)/2)-25))
        backsmall = pg.transform.scale_by(back,0.07)
        backrect = backsmall.get_rect(topleft = (0,0))
        exitsmall = pg.transform.scale_by(exit,0.07)
        exit_rect = exitsmall.get_rect(topleft = (0,0))
        if anacrect.collidepoint(pg.mouse.get_pos()) and not game_opening and char_selection:
            glow1 = True
            glow2 = False
        if orcrect.collidepoint(pg.mouse.get_pos()) and not game_opening and char_selection:
            glow1 = False
            glow2 = True
        if not anacrect.collidepoint(pg.mouse.get_pos()) and not orcrect.collidepoint(pg.mouse.get_pos()):
            glow1 = False
            glow2 = False
        if backrect.collidepoint(pg.mouse.get_pos()):
            backglow = True
        else: backglow = False
        if exit_rect.collidepoint(pg.mouse.get_pos()):
            exitglow = True
        else: exitglow = False

        if pg.mouse.get_pressed()[0] and mousetrig:
            mousetrig = False
            if exitglow and game_opening: pg.quit(); sys.exit()
            elif backglow:
                if char_selection or glow1 or glow2:
                    game_opening = True; char_selection = False; glow1 = False; glow2 = False
                if game1 or game2: char_selection = True; game1 = False; game2 = False
            elif glow1: game1 = True; game2 = False; glow1 = False; char_selection = False; game_opening = False; char_selection = False
            elif glow2: game2 = True; game1 = False; glow2 = False; char_selection = False; game_opening = False; char_selection = False
            elif game_opening: game_opening = False; char_selection = True
            elif char_selection: glow1 = False; glow2 = False; game_opening = False; char_selection = False; game1 = False; game2 = False
            elif glow1 or glow2: glow1 = False; glow2 = False; game_opening = True; char_selection = False; game1 = False; game2 = False
            elif game1 or game2: glow1 = False; glow2 = False; game_opening = False; char_selection = True; game1 = False; game2 = False

    if main_game.snake.key_pressed_recently:
        if (pg.time.get_ticks() - main_game.snake.last_key_press_time) >= KEY_PRESS_INTERVAL:
            main_game.snake.key_pressed_recently = False
    pg.display.update()
    screen.fill((7,21,36))
    if game_opening: main.Opening()
    if char_selection: main.Char_selection()
    if glow1: main.anachar_selted()
    if glow2: main.orchar_selted()
    if game1:
        main_game.draw()
        if not game_over:
            main_game.reset_game()
    if game2:
        main_game.draw_grass()
        snake.draw_snake()
        fruit.draw_apple()
        main_game.check_wall
        main_game.draw_second_score()
        main_game.high_score2()
    if game2:
        if not game_over:
            main_game.reset_game()
    main.back()
    main.exit()
    clock.tick(60)