import os
import random
import pygame
import math as m
from os import listdir
from os.path import isfile, join
from classes import *
from game_window import *
import time
import open_menu

pygame.init()

WIDTH,HEIGHT = 1000,800

def draw(window, background, bg_image, player, objects, offset_x,fruits,points,troffy,health,boxes):
    for tile in background:
        window.blit(bg_image, tile)
    troffy.draw(window, offset_x)
    for obj in objects:
        obj.draw(window, offset_x)
    for obj in points:
        obj.draw(window, offset_x)
    for obj in boxes:
        obj.draw(window, offset_x)
    for fruit in fruits:
        fruit.draw(window,offset_x)
    player.draw(window, offset_x)
    for i in range(len(health)):
        window.blit(health[i],(i*20,0))
    Pouse_Button = pygame.image.load('assets\Menu\Buttons\Pouse.png')
    Pouse_Button = pygame.transform.scale2x(Pouse_Button)
    window.blit(Pouse_Button,(940,0))

    pygame.display.update()

def flip(sprites):
    return [pygame.transform.flip(sprite, True, False) for sprite in sprites]
def load_sprite_sheets(dir1, dir2, width, height, direction=False):
    path = join("assets", dir1, dir2)
    images = [f for f in listdir(path) if isfile(join(path, f))]

    all_sprites = {}

    for image in images:
        sprite_sheet = pygame.image.load(join(path, image)).convert_alpha()

        sprites = []
        for i in range(sprite_sheet.get_width() // width):
            surface = pygame.Surface((width, height), pygame.SRCALPHA, 32)
            rect = pygame.Rect(i * width, 0, width, height)
            surface.blit(sprite_sheet, (0, 0), rect)
            sprites.append(pygame.transform.scale2x(surface))

        if direction:
            all_sprites[image.replace(".png", "") + "_right"] = sprites
            all_sprites[image.replace(".png", "") + "_left"] = flip(sprites)
        else:
            all_sprites[image.replace(".png", "")] = sprites

    return all_sprites
def get_text(text,size):
    image = pygame.image.load('assets\Menu\Text\Text (Black).png')
    text_images={}
    index=0
    alphabates = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ    0123456789.,:?!()+- '
    for j in range(image.get_height()//10):
        for i in range(image.get_width() // 8):
            surface = pygame.Surface((8,10), pygame.SRCALPHA, 32)
            rect = pygame.Rect(i * 8, j*10, 8,10)
            surface.blit(image, (0, 0), rect)
            i=0
            for x in range(size):
                i+=1
                surface = pygame.transform.scale(surface,(10*i,10*i))
            text_images[alphabates[index]] = surface
            index +=1
  
    index=0
    images=[]
    for i in range(len(text)):
        letter = text[index]
        index += 1
        images.append(text_images[letter])
    return images
def get_background(name = 'Green'):
    image = pygame.image.load(f'assets\Background\{name}.png')
    _, _, width, height = image.get_rect()
    tiles = []

    for i in range(WIDTH // width + 1):
        for j in range(HEIGHT // height + 1):
            pos = (i * width, j * height)
            tiles.append(pos)

    return tiles, image
def get_block(size,pos):
    path = join("assets", "Terrain", "Terrain.png")
    image = pygame.image.load(path).convert_alpha()
    surface = pygame.Surface((size, size), pygame.SRCALPHA, 32)
    rect = pygame.Rect(pos[0],pos[1], size, size)
    surface.blit(image, (0, 0), rect)
    return pygame.transform.scale2x(surface)
def handle_vertical_collision(player, objects, dy):
    collided_objects = []
    for obj in objects:
        if pygame.sprite.collide_mask(player, obj):
            if dy > 0:
                player.rect.bottom = obj.rect.top
                player.landed()
            elif dy < 0:
                player.rect.top = obj.rect.bottom
                player.hit_head()

            collided_objects.append(obj)

    return collided_objects
def collide(player, objects, dx):
    player.move(dx, 0)
    player.update()
    collided_object = None
    for obj in objects:
        if pygame.sprite.collide_mask(player, obj):
            collided_object = obj
            break

    player.move(-dx, 0)
    player.update()
    return collided_object
def handle_move(player, objects,PLAYER_VEL):
    keys = pygame.key.get_pressed()

    player.x_vel = 0
    collide_left = collide(player, objects, -PLAYER_VEL * 3)
    collide_right = collide(player, objects, PLAYER_VEL * 3)

    if keys[pygame.K_LEFT] and not collide_left:
        player.move_left(PLAYER_VEL)
    if keys[pygame.K_RIGHT] and not collide_right:
        player.move_right(PLAYER_VEL)

    vertical_collide = handle_vertical_collision(player, objects, player.y_vel)
    to_check = [collide_left, collide_right, *vertical_collide]
    for obj in to_check:
        if obj and obj.name == "fire":
            player.make_hit()
        if obj and obj.name =='saw':
            player.make_hit()
        if obj and obj.name =='fan':
            player.make_hit()
def handle_hit_and_collect(player,fruits,PLAYER_VEL):
    keys = pygame.key.get_pressed()

    player.x_vel = 0
    collided_object =[]
    for obj in fruits:
        if pygame.sprite.collide_mask(player, obj):
            collided_object = obj
            break

    if keys[pygame.K_LEFT]:
        player.move_left(PLAYER_VEL)
    if keys[pygame.K_RIGHT]:
        player.move_right(PLAYER_VEL)

    to_check = [collided_object]
    for obj in to_check:
        if obj and obj.name in ['Apple','Bananas','Cherries','Kiwi','Melon','Orange','Pineapple','Strawberry']:
            obj.collect(player)
            break
    
    return fruits
def handle_check_point_hit(player,check_points,PLAYER_VEL):
    keys = pygame.key.get_pressed()
    
    player.x_vel = 0
    
    if keys[pygame.K_LEFT]:
        player.move_left(PLAYER_VEL)
    if keys[pygame.K_RIGHT]:
        player.move_right(PLAYER_VEL)

    
    for obj in check_points:
        if obj and obj.animation_name == 'Checkpoint_n' and obj.rect.x < player.rect.x:
            obj.getting_checked()
        if obj and obj.animation_name == 'End':
            obj.animation_name = 'Endded'
    return check_points
def get_health(player,window):
    text = "HEALTH :" +str(player.health)
    health = get_text(text,2)
    return health
def game_over(window):
    images = get_text("GAME OVER",5)

    for i in range(len(images)):
        window.blit(images[i],(i*50+200,300))
    pygame.display.update()
    time.sleep(3)
    return True
def game_won(window):
    images = get_text("VICTORY",5)

    for i in range(len(images)):
        window.blit(images[i],(i*50+200,300))
    pygame.display.update()
    time.sleep(3)
    return True
def load_button(name,width,height):
    path = join('assets','Menu','Buttons',name+'.png')
    img = pygame.transform.scale(pygame.image.load(path),(width,height))
    return img
def show_menu(window,):
    img = load_sprite_sheets("Menu","Buttons",20,21)
    dir1= 'Menu'
    dir2 = 'Buttons'
    window.blit(img['Settings'][0],(0,0))
    window.blit(img['Volume'][0],(0,42))
    window.blit(img['Leaderboard'][0],(0,84))
    window.blit(img['Levels'][0],(0,126))
    window.blit(img['Achievements'][0],(0,168))
def click_button(clicked):
    if pygame.mouse.get_pressed()[0] and 660<pygame.mouse.get_pos()[0]<710 and 510<pygame.mouse.get_pos()[1]<560:
        clicked[10] = True
    elif pygame.mouse.get_pressed()[0] and 340<pygame.mouse.get_pos()[0]<390 and 510<pygame.mouse.get_pos()[1]<560:
        clicked[8] = True
    

    return clicked
def handle_hit_break(player,boxes,dy):
    collided_objects = []
    for box in boxes:
        if pygame.sprite.collide_mask(player, box):
            if dy < 0:
                player.rect.top = box.rect.bottom
                player.hit_head()
                box.hit()
def fall_broken_box(window,images,images_pos,init_positions,offset_x):
    for i in range(4):
        image = images[i]
        pos = images_pos[i]
        init_pos = init_positions[i]
        window.blit(image,(pos[0]-offset_x,pos[1]))

        a = pos[2]
        x = pos[0] + (-1)**i

        h = init_pos[0]
        k = init_pos[1]

        y = ((x-h)**2 + 4*a*k)/(4*a)
        pos = (x,y,a)
        images_pos[i] = pos
    pygame.display.update()
    
    if images_pos[0][1]>1500:
        return True
    else:
        return images_pos
def open_coming_soon_window(window):
    images_1 = get_text('COMMING',7)
    images_2 = get_text('SOON...',7)
    bg_image_pos , bg_image = functions.get_background()
    Keep_Open = True
    Close_Game = False
    while Keep_Open:
        for (i,j) in bg_image_pos:
            window.blit(bg_image,(i,j))
        back_Buttons = pygame.transform.scale2x(pygame.image.load('assets\Menu\Buttons\Back.png'))
        close_Buttons = pygame.transform.scale2x(pygame.image.load('assets\Menu\Buttons\Close.png'))
        window.blit(back_Buttons,(50,50))
        window.blit(close_Buttons,(930,50))

        for i in range(len(images_1)):
            window.blit(images_1[i],(i*80+100,200))
        for i in range(len(images_2)):
            window.blit(images_2[i],(i*80+100,400))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                Keep_Open = False
                Close_Game = True
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pygame.mouse.get_pos()
                    if 50<pos[0]<90 and 50<pos[1]<90:
                        Keep_Open = False

        pygame.display.update()
    return Close_Game