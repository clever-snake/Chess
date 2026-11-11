import pygame

WIDTH = 640
HEIGHT = 640
SQUARE_SIZE = 80

DARK = (108,57,42)
LIGHT = (228,170,126)

def draw_board(screen):

    for row in range(8):
        for col in range(8):
            if (row+col)%2==0:
                pygame.draw.rect(screen,LIGHT,(col*SQUARE_SIZE,row*SQUARE_SIZE,SQUARE_SIZE,SQUARE_SIZE))
            else:
                pygame.draw.rect(screen,DARK,(col*SQUARE_SIZE,row*SQUARE_SIZE,SQUARE_SIZE,SQUARE_SIZE))

pygame.init()


screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Chess")



clock = pygame.time.Clock()

running = True

while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((7,3,12))
    draw_board(screen)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
