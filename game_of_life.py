import pygame
import random
import numpy as np

pygame.init()

BLACK= (0, 0, 0)
GREY = (128, 128, 128)
YELLOW = (255, 255, 0)

WIDTH, HEIGHT = 800, 800
TILE_SIZE = 20
GRID_WIDTH = WIDTH//TILE_SIZE
GRID_HEIGHT = HEIGHT// TILE_SIZE
FPS = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

def draw_grid(positions):
    for row in range(GRID_HEIGHT):
        step = row*TILE_SIZE
        pygame.draw.line(screen, BLACK, (0,step), (WIDTH, step))

    for row in range(GRID_WIDTH):
        step = row*TILE_SIZE
        pygame.draw.line(screen, BLACK, (step, 0), (step, HEIGHT))

    for cell in positions:

        pygame.draw.rect(screen, YELLOW,(step,step,TILE_SIZE,TILE_SIZE))

def random_test(pos):
    for row in range(GRID_HEIGHT):
        for col in range(GRID_WIDTH):
            var = random.randint(0,1)
            print(var)
            if var == 1:
                pos[row,col]=1
            else:
                pos[row,col]=0

    return pos

def draw_cell(pos):
    for row in range(GRID_HEIGHT):
        for col in range(GRID_WIDTH):
            if pos[row,col]==1:
                pygame.draw.rect(screen, YELLOW,(row*TILE_SIZE,col*TILE_SIZE,TILE_SIZE,TILE_SIZE))

def cell_logic(cells):
    cell_t = cells.copy()
    for row in range(GRID_HEIGHT):
            for col in range(GRID_WIDTH):
                if 0<row<GRID_HEIGHT-1 and 0<col<GRID_WIDTH-1:
                    if True:
                        
                        sum = 0
                        sum=cells[row-1,col-1]+cells[row-1,col]+cells[row-1,col+1]+cells[row,col-1]+cells[row,col+1]+cells[row+1,col-1]+cells[row+1,col]+cells[row+1,col+1]
                        if sum < 2 or sum > 3:
                            cell_t[row,col]=0
                        if sum == 3:
                            cell_t[row,col]=1
                else:
                    cell_t[row,col]=0
    return cell_t
                    

def main():
    running = True
    life = 0
    positions = set()
    Pos = np.zeros((GRID_HEIGHT,GRID_WIDTH))
    Pos= random_test(Pos)

    #print(Pos_rand)
    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running= False
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                click_x, click_y = event.pos
                #print(f"Left click at: ({click_x}, {click_y})")
                x_grid = click_x//TILE_SIZE
                y_grid = click_y//TILE_SIZE
                Pos[x_grid,y_grid]= 1-Pos[x_grid,y_grid]
                #print(x_grid,y_grid)
            if event.type == pygame.KEYDOWN and event.key== pygame.K_SPACE:
                life = 1-life
                print("space")

        screen.fill(GREY)
        draw_grid(positions)
        draw_cell(Pos)
        if life:
            Pos= cell_logic(Pos)
        
        pygame.display.update()

    pygame.quit()

if __name__ == "__main__":
    main()