import pygame
import sys

pygame.init()


WIDTH, HEIGHT = 630, 630
LINE_WIDTH_MAIN = 10
LINE_WIDTH_SUB = 4


BOARD_ROWS, BOARD_COLS = 3, 3
SUB_BOARD_ROWS, SUB_BOARD_COLS = 3, 3

SQUARE_SIZE_MAIN = WIDTH // BOARD_COLS
SQUARE_SIZE_SUB = SQUARE_SIZE_MAIN // SUB_BOARD_COLS


BG_COLOR = (28, 170, 156)
LINE_COLOR_MAIN = (23, 145, 135)
LINE_COLOR_SUB = (90, 200, 185)
X_COLOR = (84, 84, 84)
O_COLOR = (242, 235, 211)
TEXT_COLOR = (255, 255, 255)
HIGHLIGHT_COLOR = (255, 255, 0, 100) 


screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Ultimate Tic Tac Toe')


font_winner = pygame.font.Font(None, 100)
font_restart = pygame.font.Font(None, 50)


boards = [[[[0 for _ in range(SUB_BOARD_COLS)] for _ in range(SUB_BOARD_ROWS)] for _ in range(BOARD_COLS)] for _ in range(BOARD_ROWS)]


main_board_winners = [[0 for _ in range(BOARD_COLS)] for _ in range(BOARD_ROWS)]


player = 1  
game_over = False
winner = None

active_board_coords = None



def draw_grid():
    
    screen.fill(BG_COLOR)
    
    for r in range(BOARD_ROWS):
        for c in range(BOARD_COLS):
            rect = (c * SQUARE_SIZE_MAIN, r * SQUARE_SIZE_MAIN, SQUARE_SIZE_MAIN, SQUARE_SIZE_MAIN)
            draw_sub_grid(rect)
    
    
    for i in range(1, BOARD_ROWS):
        
        pygame.draw.line(screen, LINE_COLOR_MAIN, (i * SQUARE_SIZE_MAIN, 0), (i * SQUARE_SIZE_MAIN, HEIGHT), LINE_WIDTH_MAIN)
        
        pygame.draw.line(screen, LINE_COLOR_MAIN, (0, i * SQUARE_SIZE_MAIN), (WIDTH, i * SQUARE_SIZE_MAIN), LINE_WIDTH_MAIN)

def draw_sub_grid(rect):
    
    x, y, w, h = rect
    for i in range(1, SUB_BOARD_ROWS):
        # Dikey
        pygame.draw.line(screen, LINE_COLOR_SUB, (x + i * SQUARE_SIZE_SUB, y), (x + i * SQUARE_SIZE_SUB, y + h), LINE_WIDTH_SUB)
        # Yatay
        pygame.draw.line(screen, LINE_COLOR_SUB, (x, y + i * SQUARE_SIZE_SUB), (x + w, y + i * SQUARE_SIZE_SUB), LINE_WIDTH_SUB)

def draw_figures():
    
    for main_r in range(BOARD_ROWS):
        for main_c in range(BOARD_COLS):
            
            for sub_r in range(SUB_BOARD_ROWS):
                for sub_c in range(SUB_BOARD_COLS):
                    if boards[main_r][main_c][sub_r][sub_c] == 1:
                        x = main_c * SQUARE_SIZE_MAIN + sub_c * SQUARE_SIZE_SUB
                        y = main_r * SQUARE_SIZE_MAIN + sub_r * SQUARE_SIZE_SUB
                        pygame.draw.line(screen, X_COLOR, (x + 15, y + 15), (x + SQUARE_SIZE_SUB - 15, y + SQUARE_SIZE_SUB - 15), 10)
                        pygame.draw.line(screen, X_COLOR, (x + 15, y + SQUARE_SIZE_SUB - 15), (x + SQUARE_SIZE_SUB - 15, y + 15), 10)
                    elif boards[main_r][main_c][sub_r][sub_c] == 2:
                        center_x = main_c * SQUARE_SIZE_MAIN + sub_c * SQUARE_SIZE_SUB + SQUARE_SIZE_SUB // 2
                        center_y = main_r * SQUARE_SIZE_MAIN + sub_r * SQUARE_SIZE_SUB + SQUARE_SIZE_SUB // 2
                        pygame.draw.circle(screen, O_COLOR, (center_x, center_y), SQUARE_SIZE_SUB // 2 - 15, 8)
            
            
            if main_board_winners[main_r][main_c] == 1:
                x = main_c * SQUARE_SIZE_MAIN
                y = main_r * SQUARE_SIZE_MAIN
                pygame.draw.line(screen, X_COLOR, (x + 20, y + 20), (x + SQUARE_SIZE_MAIN - 20, y + SQUARE_SIZE_MAIN - 20), 25)
                pygame.draw.line(screen, X_COLOR, (x + 20, y + SQUARE_SIZE_MAIN - 20), (x + SQUARE_SIZE_MAIN - 20, y + 20), 25)
            elif main_board_winners[main_r][main_c] == 2:
                center_x = main_c * SQUARE_SIZE_MAIN + SQUARE_SIZE_MAIN // 2
                center_y = main_r * SQUARE_SIZE_MAIN + SQUARE_SIZE_MAIN // 2
                pygame.draw.circle(screen, O_COLOR, (center_x, center_y), SQUARE_SIZE_MAIN // 2 - 20, 20)

def draw_active_board_highlight():
    
    if active_board_coords and not game_over:
        r, c = active_board_coords
       
        highlight_surf = pygame.Surface((SQUARE_SIZE_MAIN, SQUARE_SIZE_MAIN), pygame.SRCALPHA)
        highlight_surf.fill(HIGHLIGHT_COLOR)
        screen.blit(highlight_surf, (c * SQUARE_SIZE_MAIN, r * SQUARE_SIZE_MAIN))

def get_coords_from_mouse(pos):
    
    x, y = pos
    main_c = x // SQUARE_SIZE_MAIN
    main_r = y // SQUARE_SIZE_MAIN
    sub_c = (x % SQUARE_SIZE_MAIN) // SQUARE_SIZE_SUB
    sub_r = (y % SQUARE_SIZE_MAIN) // SQUARE_SIZE_SUB
    return main_r, main_c, sub_r, sub_c

def check_win(board, player):
    
    
    for col in range(3):
        if board[0][col] == player and board[1][col] == player and board[2][col] == player:
            return True
    
    for row in range(3):
        if board[row][0] == player and board[row][1] == player and board[row][2] == player:
            return True
    
    if board[0][0] == player and board[1][1] == player and board[2][2] == player:
        return True
    if board[0][2] == player and board[1][1] == player and board[2][0] == player:
        return True
    return False

def is_board_full(board):
    
    for r in range(3):
        for c in range(3):
            if board[r][c] == 0:
                return False
    return True

def update_game_state(main_r, main_c, sub_r, sub_c):
    
    global player, active_board_coords, game_over, winner

    
    boards[main_r][main_c][sub_r][sub_c] = player

    
    sub_board = boards[main_r][main_c]
    if check_win(sub_board, player):
        main_board_winners[main_r][main_c] = player
        
        if check_win(main_board_winners, player):
            winner = player
            game_over = True
    elif is_board_full(sub_board):
        main_board_winners[main_r][main_c] = 3 

    
    next_active_main_r, next_active_main_c = sub_r, sub_c
    if main_board_winners[next_active_main_r][next_active_main_c] != 0:
        
        active_board_coords = None
    else:
        active_board_coords = (next_active_main_r, next_active_main_c)
    
    
    player = 2 if player == 1 else 1

def draw_winner_message():
    
    if winner:
        text = f"OYUNCU {winner} KAZANDI!"
    else:
        
        text = "BERABERE!"
    
    rendered_text = font_winner.render(text, True, TEXT_COLOR)
    text_rect = rendered_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50))
    pygame.draw.rect(screen, LINE_COLOR_MAIN, text_rect.inflate(40, 40))
    screen.blit(rendered_text, text_rect)

    restart_text = font_restart.render("Yeniden baslatmak icin 'R' tusuna basin", True, TEXT_COLOR)
    restart_rect = restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50))
    screen.blit(restart_text, restart_rect)
    
def restart_game():
    
    global boards, main_board_winners, player, game_over, winner, active_board_coords
    boards = [[[[0 for _ in range(SUB_BOARD_COLS)] for _ in range(SUB_BOARD_ROWS)] for _ in range(BOARD_COLS)] for _ in range(BOARD_ROWS)]
    main_board_winners = [[0 for _ in range(BOARD_COLS)] for _ in range(BOARD_ROWS)]
    player = 1
    game_over = False
    winner = None
    active_board_coords = None



draw_grid()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                restart_game()
                draw_grid()

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            main_r, main_c, sub_r, sub_c = get_coords_from_mouse(event.pos)

            
            is_valid_move = False
            
            if boards[main_r][main_c][sub_r][sub_c] == 0:
                
                if main_board_winners[main_r][main_c] == 0:
                    
                    if active_board_coords is None or (main_r, main_c) == active_board_coords:
                        is_valid_move = True
            
            if is_valid_move:
                update_game_state(main_r, main_c, sub_r, sub_c)
    
    
    draw_grid()
    draw_figures()
    draw_active_board_highlight()
    if game_over:
        draw_winner_message()
    
    pygame.display.update()