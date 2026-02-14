import pygame
pygame.init()
window= pygame.display.set_mode((1000,800))

run = True




a=b = 0

while run:
    window.fill((255,255,255))
    for event in pygame.event.get():
        print(event)
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN:
            if event.key == 1073741904:
                print(a,b)
                
        
        
########################____________________-------------------------------
    keys = pygame.key.get_pressed()
    print(keys[1792]) 
    if keys[pygame.K_LEFT]:
        a-=1
    if keys[pygame.K_RIGHT]:
        a+=1
    if keys[pygame.K_UP]:
        b-=1
    if keys[pygame.K_DOWN]:
        b+=1
    
    pygame.display.update()