import pygame
from pygame.locals import *

space = [[None, None, None], [None, None, None], [None, None, None]] # Game board representation

autorestart = input("Auto-restart after game ends? (y/n): ").lower() == 'y' # Auto-restart option

player_turn = 0 # 0 for X, 1 for O

winner_combinations = [ # All possible winning combinations
    [(0, 0), (0, 1), (0, 2)],
    [(1, 0), (1, 1), (1, 2)],
    [(2, 0), (2, 1), (2, 2)],
    [(0, 0), (1, 0), (2, 0)],
    [(0, 1), (1, 1), (2, 1)],
    [(0, 2), (1, 2), (2, 2)],
    [(0, 0), (1, 1), (2, 2)],
    [(0, 2), (1, 1), (2, 0)]
]



def check_winner(): # Checks if there's a winner or a tie
    for comb in winner_combinations:
        a, b, c = comb
        if any(space[pos[0]][pos[1]] is None for pos in comb):
            continue
        check = sum([space[a[0]][a[1]], space[b[0]][b[1]], space[c[0]][c[1]]]) # if 0 -> X wins, if 3 -> O wins
        if check == 0:
            return 0
        elif check == 3:
            return 1
    if check_nobody_wins():
        return -1
    return None

def clear_board(): # Resets the game board
    for i in range(3):
        for j in range(3):
            space[i][j] = None

def check_nobody_wins(): # Checks if the board is full and nobody has won
    check = 0
    for i in range(3):
        for j in range(3):
            if space[i][j] is None:
                check+=1
    if check == 0:
        return True
    return False
        
def draw_board(screen): # Draws the game board and pieces
    screen.fill((255, 255, 255))
    pygame.draw.line(screen, (0, 0, 0), (200, 0), (200, 600), 5)
    pygame.draw.line(screen, (0, 0, 0), (400, 0), (400, 600), 5)
    pygame.draw.line(screen, (0, 0, 0), (0, 200), (600, 200), 5)
    pygame.draw.line(screen, (0, 0, 0), (0, 400), (600, 400), 5)
    
    for i in range(3):
        for j in range(3):
            if space[i][j] == 0:
                pygame.draw.line(screen, (255, 0, 0), (j * 200 + 50, i * 200 + 50), (j * 200 + 150, i * 200 + 150), 15)
                pygame.draw.line(screen, (255, 0, 0), (j * 200 + 150, i * 200 + 50), (j * 200 + 50, i * 200 + 150), 15)
            elif space[i][j] == 1:
                pygame.draw.circle(screen, (0, 0, 255), (j * 200 + 100, i * 200 + 100), 75, 15)
    pygame.display.flip()

def events_processing(event, screen, font): # Handles user input and game logic
    global player_turn, autorestart
    if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
        autorestart = False
        return True
    elif event.type == KEYDOWN and event.key == K_r:
        clear_board()
        player_turn = 0
        draw_board(screen)
    elif event.type == MOUSEBUTTONDOWN and event.button == 1:
        x, y = event.pos
        row, col = y // 200, x // 200
        if space[row][col] is None:
            space[row][col] = player_turn
            player_turn = 1 - player_turn
            draw_board(screen)
            winner = check_winner()
            if winner is not None:
                pygame.draw.rect(screen, (0, 255, 0), (0, 0, 600, 600), 10)
                if winner == 0:
                    font_surface = font.render("X wins!", True, (0, 0, 0))
                elif winner == 1:
                    font_surface = font.render("O wins!", True, (0, 0, 0))
                else:
                    font_surface = font.render("It's a tie!", True, (0, 0, 0))
                screen.blit(font_surface, (200, 250))
                pygame.display.flip()
                pygame.time.delay(2000)
                return True
                
def main(): # Main game loop
    pygame.init()
    screen = pygame.display.set_mode((600, 600))
    font = pygame.font.SysFont('Arial', 50)
    pygame.display.set_caption("Tic Tac Toe")
    draw_board(screen)
    running = True
    while running:
        for event in pygame.event.get():
            exit = events_processing(event, screen, font)
            if exit is not None:
                running = False
        pygame.time.delay(100)

    pygame.quit()

if __name__ == "__main__": # Entry point
    main()
    while autorestart:
        clear_board()
        player_turn = 0
        main()