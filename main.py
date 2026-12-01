from board import create_board, legal_moves, game_status, best_move,make_move,all_legal_moves
import os
import time
import pygame

BOARD_SIZE = 640
PANEL_WIDTH = 160
WIDTH = BOARD_SIZE + PANEL_WIDTH
HEIGHT = 640
SQUARE_SIZE = 80
START_TIME = 10 * 60   

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DARK = (108,57,42)
LIGHT = (228,170,126)
CLICKED = (149,209,123)
MOVE_COLOR = (85,180,228)
WHITE_PIECE = (255,255,255)
BLACK_PIECE = (0,0,0)
PANEL_COLOR = (30,30,30)
ACTIVE_COLOR = (60,130,70)
INACTIVE_COLOR = (60,60,60)
LOW_TIME_COLOR = (255,90,90)

def load_images():
    images = {}
    for color in "wb":
        for piece in "KQRBNP":
            name = color + piece
            path = os.path.join(BASE_DIR,"images",name + ".png")
            image = pygame.image.load(path).convert_alpha()
            images[name] = pygame.transform.smoothscale(image,(SQUARE_SIZE,SQUARE_SIZE))
    return images

def draw_pieces(screen,board,images):
    for row in range(8):
        for col in range(8):
            piece = board[row][col]
            if piece is not None:
                screen.blit(images[piece],(col*SQUARE_SIZE,row*SQUARE_SIZE))

def format_time(seconds):
    seconds = max(0,int(seconds))
    return f"{seconds//60:02d}:{seconds%60:02d}"

def draw_clocks(screen,clock_font,label_font,white_time,black_time,turn,game_over):
    pygame.draw.rect(screen,PANEL_COLOR,(BOARD_SIZE,0,PANEL_WIDTH,HEIGHT))
    boxes = [("b",black_time,40),("w",white_time,HEIGHT-40-100)]
    for color,remaining,y in boxes:
        active = (turn==color and not game_over)
        background = ACTIVE_COLOR if active else INACTIVE_COLOR
        rect = pygame.Rect(BOARD_SIZE+15,y,PANEL_WIDTH-30,100)
        pygame.draw.rect(screen,background,rect,border_radius=8)
        name = "Black" if color=="b" else "White"
        label = label_font.render(name,True,(255,255,255))
        screen.blit(label,label.get_rect(center=(rect.centerx,rect.top+22)))
        text_color = LOW_TIME_COLOR if remaining<30 else (255,255,255)
        text = clock_font.render(format_time(remaining),True,text_color)
        screen.blit(text,text.get_rect(center=(rect.centerx,rect.top+62)))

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

def draw_result(screen, font, text):
    banner = pygame.Surface((BOARD_SIZE, 100))
    banner.set_alpha(200)
    banner.fill((0, 0, 0))
    screen.blit(banner, (0, HEIGHT // 2 - 50))
    label = font.render(text, True, (255, 255, 255))
    screen.blit(label, label.get_rect(center=(BOARD_SIZE // 2, HEIGHT // 2)))

def turn_switch(board,turn):
    game_over=False
    result_text = ""

    if turn =="w":
        turn ="b"
    else:
        turn = "w"
    status = game_status(board,turn)
    if status=="Checkmate":
        if turn=="b":
            result_text = status + " - White wins."
        else:
            result_text = status + " - Black wins."
        game_over = True
    elif status=="Stalemate":
        result_text = status + " - Draw."
        game_over = True

    return turn,game_over,status,result_text

pygame.init()

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Chess")

clock = pygame.time.Clock()

running = True

font = pygame.font.SysFont(None,60)
small_font = pygame.font.SysFont(None, 22)
clock_font = pygame.font.SysFont(None, 48)

images = load_images()

board = create_board()

white_time = START_TIME
black_time = START_TIME

selected = None

moves = []
game_over = False
result_text = ""
turn ="w"

while running:
    if turn =="b" and not game_over:
        t_start = time.time()
        start,end = best_move(board,3,turn)
        t_end = time.time()
        black_time -= t_end - t_start
        clock.tick()
        make_move(board,start,end)
        turn,game_over,status,result_text = turn_switch(board,turn)
        
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN and game_over==False and turn=="w" and event.pos[0]<BOARD_SIZE:
            row = event.pos[1]//SQUARE_SIZE
            col = event.pos[0]//SQUARE_SIZE
            if selected is None:
                if board[row][col] is not None and board[row][col][0]==turn:
                    selected = (row,col)
                    moves = legal_moves(board,row,col)
            else:
                start_row,start_col = selected
                if (row,col) in moves:
                    make_move(board,selected,(row,col))
                    turn,game_over,status,result_text = turn_switch(board,turn)
                selected = None
                moves=[]


    
    screen.fill((7,3,12))
    draw_board(screen)
    if selected is not None:
        pygame.draw.rect(screen,CLICKED,(selected[1]*SQUARE_SIZE,selected[0]*SQUARE_SIZE,SQUARE_SIZE,SQUARE_SIZE))
    for r,c in moves:
        pygame.draw.rect(screen,MOVE_COLOR,(c*SQUARE_SIZE,r*SQUARE_SIZE,SQUARE_SIZE,SQUARE_SIZE))
    draw_pieces(screen,board,images)
    draw_coordinates(screen, small_font)
    draw_clocks(screen,clock_font,small_font,white_time,black_time,turn,game_over)
    if game_over:
        draw_result(screen,font,result_text)
    pygame.display.flip()

    dt = clock.tick(60)/1000
    if not game_over:
        if turn=="w":
            white_time -= dt
        else:
            black_time -= dt
        if white_time<=0:
            white_time = 0
            game_over = True
            result_text = "Time out - Black wins."
        elif black_time<=0:
            black_time = 0
            game_over = True
            result_text = "Time out - White wins."

pygame.quit()
