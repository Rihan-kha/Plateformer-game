# import kivy
import classes
import functions
import open_menu
import Start_Window
import game_window
import pygame
import pickle

pygame.init()

pygame.display.set_caption("Platformer")

WIDTH, HEIGHT = 1000, 800
FPS = 60
PLAYER_VEL = 5

window = pygame.display.set_mode((WIDTH, HEIGHT))





if __name__ == "__main__":
    Close_Game = False
    Open_Lobby = True
    Open_Game = False
    #  Level
    try:
        with open('other\\level_unlocked.dat','rb') as file:
            level_lock = pickle.load(file)
    except:
        pass
    level = 0
    for Level in level_lock:
        if Level == False:
            level+=1
        else:
            break
    # MUSIC -------------------------
    BG_music = pygame.mixer.Channel(1)
    #Others _-----------------------------------------------
    try:
        with open('Other\\selected_character.dat','rb') as file:
            character_name = pickle.load(file)
    except:
        pass
    try:
        with open('Other\\Volume.dat','rb') as file:
            volume = pickle.load(file)
    except:
        pass

    while not Close_Game:

        if Open_Lobby:
            Close_Game , character_name , level , level_lock ,volume= Start_Window.Start_window(window,character_name, level,level_lock,BG_music,volume)
            Open_Lobby = False
            Open_Game = True
            continue
        if Open_Game:
            Close_Game , Open_Lobby, Open_Game , level , level_lock , volume = game_window.main(window,character_name,level,level_lock,BG_music,volume)
    with open('other\\level_unlocked.dat','wb') as file:
        pickle.dump(level_lock,file)
    with open('other\\selected_character.dat','wb') as file:
        pickle.dump(character_name,file)
    with open('other\\Volume.dat','wb') as file:
        pickle.dump(volume,file)
    pygame.quit()

