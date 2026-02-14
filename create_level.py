import os
import random
import pygame
from os import listdir
from os.path import isfile, join
import functions
import classes
import open_menu
import Start_Window
import pickle
pygame.init()

run = True

window = pygame.display.set_mode((1000,800))

bg_image_pos , bg_image = functions.get_background()
le = pygame.image.load('assets\Menu\Buttons\Levels.png')

def open_select_block(window,active):
    box = pygame.image.load('break_box.png')
    check_points = pygame.image.load('Checkpoint_n.png')
    fruits = pygame.image.load('fruit.png')
    fire = pygame.image.load('fire.png')
    fan = pygame.image.load('fan.png')
    saw = pygame.image.load('saw.png')
    rock_head = pygame.image.load('rock_head.png')
    terrain = pygame.image.load('Terrain.png')
    troffy = pygame.image.load('Endded.png')
    lst = [box,check_points,fruits,fire,fan,rock_head,saw,troffy]
    lst_n = ['box','check_points','fruits','fire','fan','rock_head','saw',"troffy"]
    dic_n = {"grass":[96,0],"stone":[0,0],"wood":[0,64],"flower":[0,128],"o_grass":[96,64],"p_grass":[96,128]
        ,"strip":[272,0],"brick":[272,64],"gold":[272,128],"copper":[192,00],"iron":[192,64],"brown":[192,128]}

    keep_open = True
    while keep_open:

        for pos in bg_image_pos:
            window.blit(bg_image,pos)

        for i in range(8):
            pygame.draw.rect(window,(50,50,50),(i*100+100,300,50,50),10,10)
            window.blit(lst[i],(i*100+100,300))

        
        window.blit(terrain,(300,400))
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                keep_open = False
        if pygame.mouse.get_pressed()[0]:
            pos = pygame.mouse.get_pos()
            for i in range(8):
                if (i*100+100)<pos[0]<(i*100+150) and 300<pos[1]<350:
                    active = lst_n[i]
                    keep_open = False
            for n in dic_n:
                if 300+dic_n[n][0]<pos[0]<300+dic_n[n][0]+96 and 400+dic_n[n][1]<pos[1]<400+dic_n[n][1]+96:
                    active = n + 'T'
                    keep_open = False

        pygame.display.update()
    return active

def handle_mos():
    ke = pygame.key.get_pressed()
    if ke[pygame.K_LEFT]:
        return -10
    if ke[pygame.K_RIGHT]:
        return 10
    else:
        return 0

dic = {"box":[],"check_points":[],"fruits":[],"fire":[],"fan":[],"rock_head":[],"saw":[],"troffy":[],"grass":[],"stone":[],"wood":[],"flower":[],"o_grass":[],"p_grass":[],"strip":[],"brick":[],"gold":[],"copper":[],"iron":[],"brown":[]}

active = 'grassT'
all_obj = []
offset_x = 0
block_lst =[]


while run:

    for pos in bg_image_pos:
            window.blit(bg_image,pos)

    window.blit(le,(0,0))


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    offset_x += handle_mos()
                
    if pygame.mouse.get_pressed()[0]:
        pos = pygame.mouse.get_pos()
        if 0<pos[0]<40 and  0<pos[1]<40:
            active = open_select_block(window,active)

        if active[-1] == 'T':
            for i in range(-480-offset_x,1000,96):
                for j in range(0,800,96):
                    if i<pos[0]<i+96 and j<pos[1]<j+96:
                        if (offset_x+i,j)not in block_lst:
                            new_block = classes.Block(i+offset_x,j,96,active[:-1])
                            dic[active[:-1]].append((offset_x+i,j))
                            all_obj.append(new_block)
                            block_lst.append((offset_x+i,j))

        else:
            for i in range(-480-offset_x,1000,96):
                for j in range(0,800,96):
                    if i<pos[0]<i+96 and j<pos[1]<j+96:
                        if (offset_x+i,j)not in block_lst:
                            if active == 'box':
                                new_block = classes.Box(i+offset_x,j,28,24)
                            elif active == 'check_points':
                                new_block = classes.Check_Point(i+offset_x,j-30)
                            elif active == 'fruits':
                                new_block = classes.Fruits(i+offset_x,j+20,'Apple')
                            elif active == 'fire':
                                new_block = classes.Fire(i+offset_x,j+30,16,32)
                            elif active == 'fan':
                                new_block = classes.Fan(i+offset_x+6,j+84,24,12)
                            elif active == 'rock_head':
                                new_block = classes.Rock_Head(i+offset_x,j+20)
                            elif active == 'saw':
                                new_block = classes.Saw(i+offset_x,j+10)
                            elif active == 'troffy':
                                new_block = classes.End_Game(i+offset_x,j-30)
                                
                            dic[active].append((i+offset_x,j))
                            all_obj.append(new_block)
                            block_lst.append((offset_x+i,j))

    if pygame.mouse.get_pressed()[2]:
        pos = pygame.mouse.get_pos()
        for i in range(-480-offset_x,1000,96):
            for j in range(0,800,96):
                if i<pos[0]<i+96 and j<pos[1]<j+96:
                    i+=offset_x
                    pos = (i,j)
    for i in range(len(block_lst)):
        if block_lst[i] == pos:
            block_lst.pop(i)
            all_obj.pop(i)
            break
    for obj in dic:
        if pos in dic[obj]:
            dic[obj].remove(pos)
            break

        


    for obj in all_obj:
        obj.draw(window,offset_x)



    pygame.display.update()

pygame.quit()
quit
lst_name_file = ['box','check_points','fruits','fire','fan','rock_head','saw','troffy','grass','stone','wood','flower','o_grass','p_grass','strip','brick','gold','copper','iron','brown']
level = input("Enter level : ")
for file_name in lst_name_file:
    lst_del=[]
    with open(f'Levels\Level_{level}\{file_name}.dat','wb') as file:
        for pos in dic[file_name]:
            if pos not in lst_del:
                lst_del.append(pos)
                pickle.dump(pos,file)
