import pygame

pygame.init()
screen = pygame.display.set_mode((400, 300))
pygame.display.set_caption("My first Game")

font = pygame.font.Sysfont(None, 36)

text = font.render("Game started", True, (255,255,255))

running = True
while running:
    screen.fill((0,0,0))

    screen.blit(text,(100, 130))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running=False
    
    pygame.display.update()
    print("Done")

pygame.quit()