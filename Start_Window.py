import os
import random
import pygame
from os import listdir
from os.path import isfile, join
import functions
import classes
import open_menu

def Start_window(window,character_name, level ,level_lock ,BG_music,volume):
    Close_Game = False
    Close_Start_Window = False

    bg_image_pos , bg_image = functions.get_background()

    lst_all_characters = [classes.Animation(310,480,'NinjaFrog',100),classes.Animation(610,480,'MaskDude',100)
    ,classes.Animation(310,660,'VirtualGuy',100),classes.Animation(610,660,'PinkMan',100)]


    selected_character_pos_x = 400
    selected_character_pos_y = 160
    selected_character_name = character_name
    selected_character = classes.Animation(selected_character_pos_x,selected_character_pos_y,selected_character_name,200)


    while not Close_Start_Window and not Close_Game:
        #   Music
        if not BG_music.get_busy():
            BG_music.play(pygame.mixer.Sound('assets\\Music\\BG_music.mp3'))
        BG_music.set_volume(volume/100)

        for pos in bg_image_pos:
            window.blit(bg_image,pos)
        
        window.blit(functions.load_button('Play',100,70),(460,400))
        functions.show_menu(window)

        for character in lst_all_characters:
            pygame.draw.rect(window,(45,55,50),(character.rect.x-20,character.rect.y-20,140,140),20,20)

            character.loop()
            character.draw(window,0)


        selected_character = classes.Animation(selected_character_pos_x,selected_character_pos_y,selected_character_name,200)

        pygame.draw.rect(window,(45,50,55),(360,80,280,280),0,20)
        selected_character.loop()
        selected_character.draw(window,0)

        

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                Close_Game = True
                Close_Start_Window = True
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pygame.mouse.get_pos()
                    for character in lst_all_characters:  #selecting character
                        if character.rect.x-20<pos[0]<character.rect.x+120 and character.rect.y-20<pos[1]<character.rect.y+120:
                            selected_character_name = character.name
                    if 460<pos[0]<560 and 400<pos[1]<470:
                        Close_Start_Window = True
                    elif 0<pos[0]<42 and 0<pos[1]<42:
                        Close_Game = open_menu.open_lobby_menu(window,"Setting",BG_music,Volume = volume)
                    elif 0<pos[0]<42 and 42<pos[1]<84:
                        Close_Game,volume = open_menu.open_lobby_menu(window,"Volume",BG_music,Volume = volume)
                    elif 0<pos[0]<42 and 84<pos[1]<126:
                        Close_Game = open_menu.open_lobby_menu(window,"Leaderboard",BG_music,Volume = volume)
                    elif 0<pos[0]<42 and 126<pos[1]<168:
                        Close_Game , level = open_menu.open_lobby_menu(window,"Levels",BG_music, level=level,Volume = volume , level_lock=level_lock)
                    elif 0<pos[0]<42 and 168<pos[1]<210:
                        Close_Game = open_menu.open_lobby_menu(window,"Achivements",BG_music,Volume = volume)
                

        pygame.display.update()
    
    

    return Close_Game,selected_character_name , level , level_lock , volume