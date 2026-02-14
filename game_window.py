import os
import random
import pygame
from os import listdir
from os.path import isfile, join
import classes
import functions
import Start_Window
import open_menu
import pickle

pygame.init()

pygame.display.set_caption("Platformer")

WIDTH, HEIGHT = 1000, 800
FPS = 120
PLAYER_VEL = 5

window = pygame.display.set_mode((WIDTH, HEIGHT))

def main(window,character_name,level,level_lock,BG_music,volume):
    ##########LOading window
    bg_image_pos , bg_image = functions.get_background()
    for pos in bg_image_pos:
        window.blit(bg_image,pos)
        images = functions.get_text("LODING GAME ...",5)
        x=300
        for image in images:
            window.blit(image,(x,400))
            x+=40

    
    pygame.display.update()
    clock = pygame.time.Clock()
    background, bg_image = functions.get_background()

    block_size = 96
    # creating objects blocks traps fruits check_points ..........
    player = classes.Player(100, 100, 50, 50,character_name)
    #--------------------------------------------------------------------------
    #variable
    offset_x = 0
    scroll_area_width = 200
    is_collide_happen = True
    break_box_images =[]
    break_box_pos =[]
    breaked_box_init_pos = []

    run = True
    Close_Game = False
    Back_Lobby = False
    Restart = False
    #-------------------------------------------------------------------------------
    # Level---------------------------------------------------------------
    object_hit = []
    objects = []
    boxes=[]
    check_points = []
    fruits = []
    lst_name = ['fire','saw','fan','rock_head','check_points','fruits','box','troffy']
    try:
        for i in range(len(lst_name)):
            with open(f'Levels\\Level_{level}\\{lst_name[i]}.dat','rb') as file:
                while True:
                    try:
                        pos = pickle.load(file)
                        if i == 0:
                            object_hit.append(classes.Fire(pos[0],pos[1]+30,16,32))
                        elif i == 1:
                            object_hit.append(classes.Saw(pos[0],pos[1]+10))
                        elif i == 2:
                            object_hit.append(classes.Fan(pos[0],pos[1]+84,24,12))
                        elif i == 3:
                            object_hit.append(classes.Rock_Head(pos[0],pos[1]))
                        elif i==4:
                            check_points.append(classes.Check_Point(pos[0],pos[1]-30))
                        elif i == 5:
                            fruits.append(classes.Fruits(pos[0],pos[1]+20,'Apple'))
                        elif i == 6:
                            boxes.append(classes.Box(pos[0],pos[1],28,24))
                        elif i == 7:
                            troffy = classes.End_Game(pos[0],pos[1]-30)
                    except:
                        break
    except:
        Close_Game  = functions.open_coming_soon_window(window)
        run = False
        Back_Lobby = True
    for obj in object_hit:
        obj.on()
    lst_name = ['grass','stone','wood','flower','o_grass','p_grass','strip','brick','gold','copper','iron','brown']
    try:
        for name in lst_name:
            with open(f'Levels\\Level_{level}\\{name}.dat','rb') as file:
                while True:
                    try:
                        pos = pickle.load(file)
                        objects.append(classes.Block(pos[0],pos[1],block_size,name))
                    except:
                        break
    except:
        Close_Game  = functions.open_coming_soon_window(window)
        run = False
        Back_Lobby = True
    objects =[*object_hit,*objects]
    


# ------------------------------------------------------------------------------------------------------
    
    while (run and not Close_Game):
        clock.tick(FPS)
        if not BG_music.get_busy():
            BG_music.play(pygame.mixer.Sound('assets\\Music\\BG_music.mp3'))
        BG_music.set_volume(volume/100)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                Close_Game = True
                run = False
                break

            if event.type == pygame.FINGERDOWN:
                x = event.x*window.get_width()
                y = event.y*window.get_height()

                
            if event.type == pygame.KEYDOWN:
                if (event.key == pygame.K_SPACE or event.key == pygame.K_UP) and player.jump_count < 2:
                    player.jump()
            if event.type == pygame.MOUSEBUTTONDOWN:
                # handling pouse
                if event.button == 1:
                    pos = pygame.mouse.get_pos()
                    if 940<pos[0]<980 and 0<pos[1]<40:
                        Close_Game,Back_Lobby,Restart,volume = open_menu.open_ingame_menu(window,volume,BG_music)
                                        
        if player.kill():
            is_collide_happen = False
        if player.rect.x > troffy.rect.x:
            troffy.Endded()
        if player.rect.y >HEIGHT:
            run = not(functions.game_over(window))
            Back_Lobby = True
        if troffy.animation_name == 'Endded':
            run = not(functions.game_won(window))
            level +=1
            level_lock[level-1] = False
            Back_Lobby = True
        
        # Working animation
        player.loop(FPS)
        for obj in object_hit:
            obj.loop()

        #  Handling broakable box
        for box in boxes:
            if box.loop():
                images , images_pos ,init_pos= box.Break()
                boxes.remove(box)
                break_box_images.append(images)
                break_box_pos.append(images_pos)
                breaked_box_init_pos.append(init_pos)
        x=0
        while x!=len(break_box_images):
            images = break_box_images[x]
            images_pos = break_box_pos[x]
            init_pos = breaked_box_init_pos[x]
            break_box_pos[x] = functions.fall_broken_box(window,images,images_pos,init_pos,offset_x)
            if break_box_pos[x] == True:
                break_box_pos.remove(True)
                breaked_box_init_pos.remove(init_pos)
                break_box_images.remove(images)
            else:
                x+=1
################################################

        
        troffy.loop()
        for point in check_points:
            point.loop()
        for fruit in fruits:
            check = fruit.loop()
            if check:
                fruits.remove(fruit) 
        #  checking collision
        fruits = functions.handle_hit_and_collect(player,fruits,PLAYER_VEL)
        functions.handle_check_point_hit(player,check_points,PLAYER_VEL)
        functions.handle_hit_break(player,boxes,player.y_vel)

        if is_collide_happen:
            functions.handle_move(player, objects,PLAYER_VEL)
        #  displaying screen
        health = functions.get_health(player,window)
        functions.draw(window, background, bg_image, player, objects, offset_x,fruits,check_points,troffy,health,boxes)


        if ((player.rect.right - offset_x >= WIDTH - scroll_area_width) and player.x_vel > 0) or (
                (player.rect.left - offset_x <= scroll_area_width) and player.x_vel < 0):
            offset_x += player.x_vel

        if Back_Lobby or Restart:
            run = False

    return Close_Game,Back_Lobby , Restart , level , level_lock , volume


