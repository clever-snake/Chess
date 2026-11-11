from board import create_board
import pygame

WIDTH = 640
HEIGHT = 640
SQUARE_SIZE = 80

DARK = (108,57,42)
LIGHT = (228,170,126)

WHITE_PIECE = (255,255,255)
BLACK_PIECE = (0,0,0)

def draw_pieces(screen,board,font):
    for row in range(8):
        for col in range(8):
            piece = board[row][col]
            if piece is not None:
                x_center = (col*SQUARE_SIZE) + (SQUARE_SIZE//2)
                y_center = (row*SQUARE_SIZE) + (SQUARE_SIZE//2)
                if piece[0]=="w":
                    color = WHITE_PIECE
                else:
                    color = BLACK_PIECE
                text = font.render(piece[1],True,color)
                text_rect = text.get_rect(center = (x_center,y_center))
                screen.blit(text,text_rect)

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

font = pygame.font.SysFont(None,60)

board = create_board();

while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((7,3,12))
    draw_board(screen)
    draw_pieces(screen,board,font)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
