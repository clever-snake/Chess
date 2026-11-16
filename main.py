from board import create_board, legal_moves
import pygame

WIDTH = 640
HEIGHT = 640
SQUARE_SIZE = 80

DARK = (108,57,42)
LIGHT = (228,170,126)
CLICKED = (149,209,123)
MOVE_COLOR = (85,180,228)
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

def draw_coordinates(screen, small_font):
    for i in range(8):
        number_color = DARK if i % 2 == 0 else LIGHT
        number = small_font.render(str(8 - i), True, number_color)
        screen.blit(number, (4, i * SQUARE_SIZE + 4))

        letter_color = DARK if i % 2 == 1 else LIGHT
        letter = small_font.render("ABCDEFGH"[i], True, letter_color)
        rect = letter.get_rect(bottomright=((i + 1) * SQUARE_SIZE - 4, HEIGHT - 4))
        screen.blit(letter, rect)

pygame.init()

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Chess")

clock = pygame.time.Clock()

running = True

font = pygame.font.SysFont(None,60)
small_font = pygame.font.SysFont(None, 22)

board = create_board();

selected = None

moves = []

turn ="w"
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            row = event.pos[1]//SQUARE_SIZE
            col = event.pos[0]//SQUARE_SIZE
            if selected is None:
                if board[row][col] is not None and board[row][col][0]==turn:
                    selected = (row,col)
                    moves = legal_moves(board,row,col)
            else:
                start_row,start_col = selected
                if (row,col) in moves:
                    board[row][col] = board[start_row][start_col]
                    board[start_row][start_col]=None
                    if turn=="w":
                        turn ="b"
                    else:
                        turn ="w"
                selected = None
                moves=[]


    
    screen.fill((7,3,12))
    draw_board(screen)
    if selected is not None:
        pygame.draw.rect(screen,CLICKED,(selected[1]*SQUARE_SIZE,selected[0]*SQUARE_SIZE,SQUARE_SIZE,SQUARE_SIZE))
    for r,c in moves:
        pygame.draw.rect(screen,MOVE_COLOR,(c*SQUARE_SIZE,r*SQUARE_SIZE,SQUARE_SIZE,SQUARE_SIZE))
    draw_pieces(screen,board,font)
    draw_coordinates(screen, small_font)
    pygame.display.flip()

    clock.tick(60)

pygame.quit()
