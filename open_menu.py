import os
import random
import pygame
from os import listdir
from os.path import isfile, join
import functions
import classes
import Start_Window

pygame.init()

def open_lobby_menu(window,wtopen ,BG_music ,level=None ,level_lock=None,Volume=None):

    bg_image_pos , bg_image = functions.get_background()
    level_image =[]
    for i in range(1,51):
        level_image.append(pygame.image.load(f'assets\Menu\Levels\{i}.png'))
    Close_Game = False
    Keep_Open = True
    increament_Volume = False
    while Keep_Open:
        #   Music
        if not BG_music.get_busy():
            BG_music.play(pygame.mixer.Sound('assets\Music\BG_music.mp3'))
        BG_music.set_volume(Volume/100)

        for (i,j) in bg_image_pos:
            window.blit(bg_image,(i,j))

        back_Buttons = pygame.transform.scale2x(pygame.image.load('assets\Menu\Buttons\Back.png'))
        close_Buttons = pygame.transform.scale2x(pygame.image.load('assets\Menu\Buttons\Close.png'))
        window.blit(back_Buttons,(50,50))
        window.blit(close_Buttons,(930,50))


        if wtopen == 'Settings':
            pass
        elif wtopen == 'Volume':
            pygame.draw.rect(window,(0,0,255),(400,300,Volume*2,20))
            pygame.draw.rect(window,(0,0,0),(400,300,200,20),1,2)
            images = functions.get_text(str(round(Volume)),3)
            for i in range(len(images)):
                window.blit(images[i],(i*20+610,300))

        if Volume>100:
            Volume = 100
        if Volume <0:
            Volume = 0
        elif wtopen == 'Leaderboard':
            pass
        elif wtopen == 'Levels':
            x=0
            for i in range(5):
                for j in range(10):
                    Lock_image = pygame.image.load('assets\Menu\Levels\Lock.png')
                    image = level_image[x]
                    image = pygame.transform.scale(image,(50,50))
                    window.blit(image,(j*70 +150 , i*100 +160))
                    Lock_image = pygame.transform.scale(Lock_image,(45,50))
                    if level_lock[x]:
                        window.blit(Lock_image,(j*70 +150 , i*100 +160))
                    if level_lock[x] == False:
                        if pygame.mouse.get_pressed()[0] :
                            pos = pygame.mouse.get_pos()
                            if j*70+150< pos[0] <j*70+200 and i*100+160 <pos[1]< i*100+210:
                                level = x+1
                                Keep_Open = False
                    x+=1


        elif wtopen == 'Achievements':
            pass


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                Keep_Open = False
                Close_Game = True
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pygame.mouse.get_pos()
                    if wtopen== 'Volume':
                        increament_Volume = True
                        init_pos = pygame.mouse.get_pos()[0]
                    if 50<pos[0]<90 and 50<pos[1]<90:
                        Keep_Open = False
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    if wtopen == 'Volume':
                        increament_Volume = False

    # ############_---------------------------------------------
        if increament_Volume:
            final_pos = pygame.mouse.get_pos()[0]
            Volume +=(final_pos - init_pos)/3
            init_pos = final_pos
            if Volume>100:
                Volume = 100
            if Volume <0:
                Volume = 0

        


        pygame.display.update()
    
    if wtopen == 'Levels':
        return Close_Game , level
    if wtopen == 'Volume':
        return Close_Game , Volume
    else:
        return Close_Game

def open_ingame_menu(window,Volume,BG_music):

    Keep_Open = True
    Close_Game = False
    Back_Lobby = False
    Restart = False
    increament_Volume = False
    bg_image_pos , bg_image = functions.get_background()

    while Keep_Open:

        if  not BG_music.get_busy():
            BG_music.play(pygame.mixer.Sound('assets\Music\BG_music.mp3'))
        BG_music.set_volume(Volume/100)

        for (i,j) in bg_image_pos:
            window.blit(bg_image,(i,j))

        Back_Button = pygame.transform.scale(pygame.image.load('assets\Menu\Buttons\Back.png'),(100,100))
        Play_Button = pygame.transform.scale(pygame.image.load('assets\Menu\Buttons\Play.png'),(100,100))
        Restart_Button = pygame.transform.scale(pygame.image.load('assets\Menu\Buttons\Restart.png'),(100,100))
        Volume_Button = pygame.transform.scale(pygame.image.load('assets\Menu\Buttons\Volume.png'),(100,100))

        window.blit(Back_Button,(375,275))
        window.blit(Play_Button,(525,275))
        window.blit(Restart_Button,(375,425))
        window.blit(Volume_Button,(525,425))

        pygame.draw.rect(window,(0,0,255),(650,465,Volume *2,20))
        pygame.draw.rect(window,(0,0,0),(650,465,200,20),1,2)
        images = functions.get_text(str(round(Volume)),3)
        for i in range(len(images)):
            window.blit(images[i],(i*20+860,465))
        


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                Keep_Open = False
                Close_Game = True

            if event.type == pygame.FINGERDOWN:
                x = event.x*window.get_width()
                y = event.y*window.get_height()
                pos =(x,y)
                if 650<pos[0]<850 and 465<pos[1]<485:
                    increament_Volume = True
                    init_pos = pos[0]
            # Hendeling mouse click
                if 525<pos[0]<625 and 275<pos[1]<375:  #resume
                    Keep_Open = False
                if 375<pos[0]<475 and 275<pos[1]<375:  # back
                    Keep_Open = False
                    Back_Lobby = True
                if 375<pos[0]<475 and 425<pos[1]<525:  # restart
                    Keep_Open = False
                    Restart = True


            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    increament_Volume = False

    # ############_---------------------------------------------
        if increament_Volume:
            final_pos = pygame.mouse.get_pos()[0]
            Volume +=(final_pos - init_pos)/3
            init_pos = final_pos
            if Volume>100:
                Volume = 100
            if Volume <0:
                Volume = 0


        pygame.display.update()
        
    return Close_Game , Back_Lobby , Restart , Volume