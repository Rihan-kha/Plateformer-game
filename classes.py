import os
import random
import pygame
import math as m
from os import listdir
from os.path import isfile, join
import functions
import open_menu

pygame.init()

class Player(pygame.sprite.Sprite):
    COLOR = (255, 0, 0)
    GRAVITY = 1
    
    ANIMATION_DELAY = 2

    def __init__(self, x, y, width, height,character_name):
        super().__init__()
        self.SPRITES = functions.load_sprite_sheets("MainCharacters", character_name, 32, 32, True)
        self.rect = pygame.Rect(x, y, width, height)
        self.x_vel = 0
        self.y_vel = 0
        self.mask = None
        self.sprite_sheet = 'idle'
        self.direction = "left"
        self.animation_count = 0
        self.fall_count = 0
        self.jump_count = 0
        self.hit = False
        self.hit_count = 0
        self.health =200

    def health_plus(self):
        self.health = self.health + 100
        if self.health > 200:
            self.health = 200
    def health_down(self):
        self.health -=1
        if self.health <0:
            self.health = 0
    def kill(self):
        if self.health == 0:
            return True
    def jump(self):
        self.y_vel = -self.GRAVITY * 8
        self.animation_count = 0
        self.jump_count += 1
        if self.jump_count == 1:
            self.fall_count = 0
    def move(self, dx, dy):
        self.rect.x += dx
        self.rect.y += dy
    def make_hit(self):
        self.hit = True
    def move_left(self, vel):
        self.x_vel = -vel
        if self.direction != "left":
            self.direction = "left"
            self.animation_count = 0
    def move_right(self, vel):
        self.x_vel = vel
        if self.direction != "right":
            self.direction = "right"
            self.animation_count = 0
    def loop(self, fps):
        self.y_vel += min(1, (self.fall_count / fps) * self.GRAVITY)
        self.move(self.x_vel, self.y_vel)

        if self.hit:
            self.hit_count += 1
        if self.hit_count > fps * 2:
            self.hit = False
            self.hit_count = 0

        if self.sprite_sheet == 'hit':
            self.health_down()
        self.fall_count += 1
        self.update_sprite()
    def landed(self):
        self.fall_count = 0
        self.y_vel = 0
        self.jump_count = 0
    def hit_head(self):
        self.count = 0
        self.y_vel *= -1
    def update_sprite(self):
        self.sprite_sheet = "idle"
        if self.hit:
            self.sprite_sheet = "hit"
        elif self.y_vel < 0:
            if self.jump_count == 1:
                self.sprite_sheet = "jump"
            elif self.jump_count == 2:
                self.sprite_sheet = "double_jump"
        elif self.y_vel > self.GRAVITY * 2:
            self.sprite_sheet = "fall"
        elif self.x_vel != 0:
            self.sprite_sheet = "run"

        sprite_sheet_name = self.sprite_sheet + "_" + self.direction
        sprites = self.SPRITES[sprite_sheet_name]
        sprite_index = (self.animation_count //
                        self.ANIMATION_DELAY) % len(sprites)
        self.sprite = sprites[sprite_index]
        self.animation_count += 1
        self.update()
    def update(self):
        self.rect = self.sprite.get_rect(topleft=(self.rect.x, self.rect.y))
        self.mask = pygame.mask.from_surface(self.sprite)
    def draw(self, win, offset_x):
        win.blit(self.sprite, (self.rect.x - offset_x, self.rect.y))

class Object(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, name=None):
        super().__init__()
        self.rect = pygame.Rect(x, y, width, height)
        self.image = pygame.Surface((width, height), pygame.SRCALPHA)
        self.width = width
        self.height = height
        self.name = name

    def draw(self, win, offset_x):
        win.blit(self.image, (self.rect.x - offset_x, self.rect.y))

class Block(Object):
    
    def __init__(self, x, y, size , name="grass"):
        super().__init__(x, y, size, size)
        dic_block_pos = {"grass":[96,0],"stone":[0,0],"wood":[0,64],"flower":[0,128],"o_grass":[96,64],"p_grass":[96,128]
        ,"strip":[272,0],"brick":[272,64],"gold":[272,128],"copper":[192,00],"iron":[192,64],"brown":[192,128]}
        pos=dic_block_pos[name]
        block = functions.get_block(size,pos)
        self.image.blit(block, (0, 0))
        self.mask = pygame.mask.from_surface(self.image)

class Fire(Object):
    ANIMATION_DELAY = 3

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, "fire")
        self.fire = functions.load_sprite_sheets("Traps", "Fire", width, height)
        self.image = self.fire["off"][0]
        self.mask = pygame.mask.from_surface(self.image)
        self.animation_count = 0
        self.animation_name = "off"

    def on(self):
        self.animation_name = "on"

    def off(self):
        self.animation_name = "off"

    def loop(self):
        sprites = self.fire[self.animation_name]
        sprite_index = (self.animation_count //
                        self.ANIMATION_DELAY) % len(sprites)
        self.image = sprites[sprite_index]
        self.animation_count += 1

        self.rect = self.image.get_rect(topleft=(self.rect.x, self.rect.y))
        self.mask = pygame.mask.from_surface(self.image)

class Fan(Object):
    ANIMATION_DELAY = 2

    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, "fan")
        self.fan = functions.load_sprite_sheets("Traps", "Fan", width, height)
        self.image = self.fan["off"][0]
        self.mask = pygame.mask.from_surface(self.image)
        self.animation_count = 0
        self.animation_name = "off"

    def on(self):
        self.animation_name = "on"

    def off(self):
        self.animation_name = "off"

    def loop(self):
        sprites = self.fan[self.animation_name]
        sprite_index = (self.animation_count //
                        self.ANIMATION_DELAY) % len(sprites)
        self.image = sprites[sprite_index]
        self.animation_count += 1

        self.rect = self.image.get_rect(topleft=(self.rect.x, self.rect.y))
        self.mask = pygame.mask.from_surface(self.image)

class Rock_Head(Object):
    ANIMATION_DELAY = 12

    def __init__(self,x,y):
        super().__init__(x,y,48,48,"rock head")
        self.rock_head = functions.load_sprite_sheets("Traps", "Rock Head", 42, 42)
        self.image = self.rock_head["Idle"][0]
        self.mask = pygame.mask.from_surface(self.image)
        self.animation_count = 0
        self.animation_name = "Idle"

    def on(self):
        self.animation_name = "Blink (42x42)"

    def off(self):
        self.animation_name = "Idle"

    def loop(self):
        sprites = self.rock_head[self.animation_name]
        sprite_index = (self.animation_count //self.ANIMATION_DELAY) % len(sprites)
        self.image = sprites[sprite_index]
        self.animation_count += 1

        self.rect = self.image.get_rect(topleft=(self.rect.x, self.rect.y))
        self.mask = pygame.mask.from_surface(self.image)

class Saw(Object):
    ANIMATION_DELAY = 2

    def __init__(self,x,y):
        super().__init__(x,y,38,38,'saw')
        self.saw = functions.load_sprite_sheets("Traps","Saw",38,38)
        self.image = self.saw['off'][0]
        self.mask = pygame.mask.from_surface(self.image)
        self.animation_count =0
        self.animation_name = 'off'
    
    def on(self):
        self.animation_name = 'on'
    def off(self):
        self.animation_name = 'off'
    
    def loop(self):
        sprites = self.saw[self.animation_name]
        sprite_index = (self.animation_count//self.ANIMATION_DELAY) % len(sprites)
        self.image = sprites[sprite_index]
        self.animation_count +=1
        
        self.rect = self.image.get_rect(topleft=(self.rect.x,self.rect.y))
        self.mask = pygame.mask.from_surface(self.image)

        if self.animation_count // self.ANIMATION_DELAY >len(sprites):
            self.animation_count = 1

class Fruits(Object):
    ANIMATION_DELAY = 2

    def __init__(self,x,y,name):
        super().__init__(x,y,32,32,name)
        self.fruits = functions.load_sprite_sheets("Items","Fruits",32,32)
        self.image = self.fruits[self.name][0]
        self.mask = pygame.mask.from_surface(self.image)
        self.animation_count = 0
        self.animation_name = self.name
    
    def collect(self,player):
        if self.animation_name != 'Collected':
            self.animation_name = 'Collected'
            player.health_plus()
    def loop(self):
        sprites = self.fruits[self.animation_name]
        sprite_index = (self.animation_count//self.ANIMATION_DELAY)%len(sprites)
        self.image = sprites[sprite_index]
        self.animation_count += 1
        self.rect = self.image.get_rect(topleft=(self.rect.x,self.rect.y))
        self.mask = pygame.mask.from_surface(self.image)

        if self.animation_name == 'Collected' and (self.animation_count//self.ANIMATION_DELAY)>len(sprites)\
             and sprite_index ==5:
            return True

class Check_Point(Object):
    ANIMATION_DELAY = 2
    
    def __init__(self,x,y):
        super().__init__(x,y,64,64)
        self.check_point = functions.load_sprite_sheets('Items','Checkpoints\Checkpoint',64,64)
        self.image = self.check_point['Checkpoint_n'][0]
        self.mask = pygame.mask.from_surface(self.image)
        self.animation_count = 0
        self.animation_name = 'Checkpoint_n'
    
    def getting_checked(self):
        self.animation_name = 'Checkpoint_ny'
    def get_checked(self):
        self.animation_name = 'Checkpoint_y'
    
    def loop(self):
        sprites = self.check_point[self.animation_name]
        sprite_index = (self.animation_count//self.ANIMATION_DELAY)%len(sprites)
        self.image = sprites[sprite_index]
        self.animation_count+=1
        self.rect = self.image.get_rect(topleft=(self.rect.x,self.rect.y))
        self.mask = pygame.mask.from_surface(self.image)

        if self.animation_name == 'Checkpoint_ny' and\
             (self.animation_count//self.ANIMATION_DELAY)>len(sprites)\
             and sprite_index ==5:
            self.get_checked()

class Start_Game(Object):
    ANIMATION_DELAY = 3

    def __init__(self,x,y):
        super().__init__(x,y,64,64)       
        self.start_game = functions.load_sprite_sheets('Items','Checkpoints\Start',64,64)
        self.image = self.start_game['Start'][0]
        self.mask = pygame.mask.from_surface(self.image)
        self.animation_count = 0
        self.animation_name = 'Start'

    def loop(self):
        sprites = self.start_game[self.animation_name]
        sprite_index = (self.animation_count//self.ANIMATION_DELAY)%len(sprites)
        self.image = sprites[sprite_index]
        self.animation_count +=1
        self.rect = self.image.get_rect(topleft=(self.rect.x,self.rect.y))
        self.mask = pygame.mask.from_surface(self.image)

        if self.animation_name == 'Start' \
            and sprite_index >15:
            self.animation_name = 'Started'

class End_Game(Object):
    ANIMATION_DELAY = 3

    def __init__(self,x,y):
        super().__init__(x,y,64,64)
        self.end_game = functions.load_sprite_sheets('Items','Checkpoints\End',64,64)
        self.image = self.end_game['End_'][0]
        self.mask = pygame.mask.from_surface(self.image)
        self.animation_count= 0
        self.animation_name = 'End_'
    
    def Endded(self):
        self.animation_name = 'Endded'
        
    def loop(self):
        sprites = self.end_game[self.animation_name]
        sprite_index  = (self.animation_count//self.ANIMATION_DELAY)%len(sprites)
        self.image = sprites[sprite_index]
        self.animation_count += 1
        self.rect = self.image.get_rect(topleft=(self.rect.x,self.rect.y))
        self.mask = pygame.mask.from_surface(self.image)

class Box(Object):
    ANIMATION_DELAY = 3

    def __init__(self,x,y,width,height):
        super().__init__(x,y,width,height)
        self.box = functions.load_sprite_sheets('Items',f'Boxes\Box1',width,height)
        self.image = self.box['Idle_box'][0]
        self.mask = pygame.mask.from_surface(self.image)
        self.animation_count = 0
        self.no_of_times_animation_happen = 0
        self.animation_name = 'Idle_box'
    
    def Break(self):
        self.animation_name = 'Break'
        sprites = self.box[self.animation_name]
        images = [sprites[0],sprites[1],sprites[2],sprites[3]]

        images_pos = [(self.rect.x,self.rect.y,2),(self.rect.x+28,self.rect.y,4)
        ,(self.rect.x,self.rect.y+24,5),(self.rect.x+28,self.rect.y+24,6)]

        init_pos = [(self.rect.x,self.rect.y,2),(self.rect.x+28,self.rect.y,4)
        ,(self.rect.x,self.rect.y+24,5),(self.rect.x+28,self.rect.y+24,6)]

        return images,images_pos , init_pos

    def hit(self):
        self.animation_name = 'Hit'

    def loop(self):
        if self.animation_name == 'Hit':
            sprites = self.box['Hit']
            sprite_index = (self.animation_count//self.ANIMATION_DELAY)%len(sprites)
            self.image = sprites[sprite_index]
            self.animation_count+=1
            self.rect = self.image.get_rect(topleft=(self.rect.x,self.rect.y))
            self.mask = pygame.mask.from_surface(self.image)

            if self.animation_count > len(sprites):
                self.animation_count = 0
                self.no_of_times_animation_happen+=1
            if self.no_of_times_animation_happen > 7:
                return True

class Animation(Object):
    ANIMATION_DELAY = 2

    def __init__(self,x,y,name,size):
        super().__init__(x,y,32,32,name)
        self.size = size
        self.sprites = functions.load_sprite_sheets('MainCharacters',name,32,32)
        self.image = self.sprites['idle'][0]
        self.mask = pygame.mask.from_surface(self.image)
        self.animation_count = 0
        self.animation_name = 'idle'
    
    def loop(self):
        sprites = self.sprites[self.animation_name]
        sprite_index = (self.animation_count//self.ANIMATION_DELAY)%len(sprites)
        self.image = sprites[sprite_index]
        self.image = pygame.transform.scale(self.image,(self.size,self.size))
        self.animation_count += 1
        self.rect = self.image.get_rect(topleft=(self.rect.x,self.rect.y))
        self.mask = pygame.mask.from_surface(self.image)
