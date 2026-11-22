import math

import numpy as np
import pygame

from .levels import LEVEL_14


class MarkNeighbors:
    already_marked: set[tuple[int, int]]
    color_map: np.ndarray
    cover: np.ndarray
    color_id: int

    def __init__(self, color_map, cover, color_id):
        self.already_marked = set()
        self.color_map = color_map
        self.cover = cover
        self.color_id = color_id
    
    def increment_neighbors(self, x, y):
        if (x, y) in self.already_marked:
            return
        if self.color_map[y, x] != self.color_id:
            return
        
        self.already_marked.add((x, y))
        self.cover[y, x] += 1

        if x > 0: self.increment_neighbors(x-1, y)
        if x < len(self.color_map)-1: self.increment_neighbors(x+1, y)
        if y > 0: self.increment_neighbors(x, y-1)
        if y < len(self.color_map)-1: self.increment_neighbors(x, y+1)
    
    def decrement_neighbors(self, x, y):
        if (x, y) in self.already_marked:
            return
        if self.color_map[y, x] != self.color_id:
            return
        
        self.already_marked.add((x, y))
        self.cover[y, x] -= 1

        if x > 0: self.decrement_neighbors(x-1, y)
        if x < len(self.color_map)-1: self.decrement_neighbors(x+1, y)
        if y > 0: self.decrement_neighbors(x, y-1)
        if y < len(self.color_map)-1: self.decrement_neighbors(x, y+1)


def main() -> None:
    pygame.init()
    
    WINDOW_SIZE = 1050
    
    grid_colors_map = LEVEL_14

    GRID_SIZE = len(grid_colors_map)
    
    BLOCK_SIZE = WINDOW_SIZE / GRID_SIZE
    H_BLOCK_SIZE = BLOCK_SIZE * 0.5
    
    grid = np.zeros((GRID_SIZE, GRID_SIZE), dtype=np.uint8)

    assert len(grid_colors_map) == GRID_SIZE
    
    grid_colors = [
        0xb4befe, 0xf38ba8, 0x94e2d5, 0x6c7086,
        0xfab387, 0xf9e2af, 0xeba0ac, 0x89b4fa,
        0xf5e0dc, 0xa6e3a1, 0xffa0ff, 0xa0ff00,
        0xff0000, 0xff00ff, 0x00ffff, 0x0000ff
    ]
    assert len(grid_colors) >= GRID_SIZE
    
    cover = np.zeros((GRID_SIZE, GRID_SIZE), dtype=np.uint8)
    
    screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
    clock = pygame.time.Clock()
    
    block_margin_ratio = 0.3
    block_margin = BLOCK_SIZE * block_margin_ratio
    
    continuous_cross = False
    continuous_clear = False
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    grid = np.zeros((GRID_SIZE, GRID_SIZE), dtype=np.uint8)
                    cover = np.zeros((GRID_SIZE, GRID_SIZE), dtype=np.uint8)
            
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    continuous_cross = False
                
                elif event.button == 3:
                    continuous_clear = False
                    
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    mouse_x, mouse_y = event.pos
                    grid_x = int(mouse_x // BLOCK_SIZE)
                    grid_y = int(mouse_y // BLOCK_SIZE)
                    
                    if grid[grid_y, grid_x] == 0:
                        continuous_cross = True
                    
                    if grid[grid_y, grid_x] != 1 or cover[grid_y, grid_x] <= 0:
                        grid[grid_y, grid_x] = (grid[grid_y, grid_x] + 1) % 3
                    
                    if grid[grid_y, grid_x] == 2:
                        cover[grid_y, grid[grid_y, :] < 3] += 1
                        cover[grid[:, grid_x] < 3, grid_x] += 1
                        diags = [(grid_y-1, grid_x-1), (grid_y-1, grid_x+1), (grid_y+1, grid_x-1), (grid_y+1, grid_x+1)]
                        for rr, cc in diags:
                            if 0 <= rr < GRID_SIZE and 0 <= cc < GRID_SIZE and grid[rr, cc] < 3:
                                cover[rr, cc] += 1
                        
                        incrementor = MarkNeighbors(grid_colors_map, cover, grid_colors_map[grid_y, grid_x])
                        incrementor.increment_neighbors(grid_x, grid_y)
                    
                    if grid[grid_y, grid_x] == 0:
                        cover[grid_y, cover[grid_y, :] > 0] -= 1
                        cover[cover[:, grid_x] > 0, grid_x] -= 1
                        diags = [(grid_y-1, grid_x-1), (grid_y-1, grid_x+1), (grid_y+1, grid_x-1), (grid_y+1, grid_x+1)]
                        for rr, cc in diags:
                            if 0 <= rr < GRID_SIZE and 0 <= cc < GRID_SIZE and cover[rr, cc] > 0:
                                cover[rr, cc] -= 1
                        
                        decrementor = MarkNeighbors(grid_colors_map, cover, grid_colors_map[grid_y, grid_x])
                        decrementor.decrement_neighbors(grid_x, grid_y)
                
                elif event.button == 3:
                    mouse_x, mouse_y = event.pos
                    grid_x = int(mouse_x // BLOCK_SIZE)
                    grid_y = int(mouse_y // BLOCK_SIZE)
                    
                    if grid[grid_y, grid_x] == 1:
                        continuous_clear = True
                    
                    if grid[grid_y, grid_x] == 2:
                        cover[grid_y, cover[grid_y, :] > 0] -= 1
                        cover[cover[:, grid_x] > 0, grid_x] -= 1
                        diags = [(grid_y-1, grid_x-1), (grid_y-1, grid_x+1), (grid_y+1, grid_x-1), (grid_y+1, grid_x+1)]
                        for rr, cc in diags:
                            if 0 <= rr < GRID_SIZE and 0 <= cc < GRID_SIZE and cover[rr, cc] > 0:
                                cover[rr, cc] -= 1
                        
                        decrementor = MarkNeighbors(grid_colors_map, cover, grid_colors_map[grid_y, grid_x])
                        decrementor.decrement_neighbors(grid_x, grid_y)

                    grid[grid_y, grid_x] = 0
                    
        
        if continuous_cross:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            if 0 <= mouse_x < WINDOW_SIZE and 0 <= mouse_y < WINDOW_SIZE:
                grid_x = int(mouse_x // BLOCK_SIZE)
                grid_y = int(mouse_y // BLOCK_SIZE)
                
                if grid[grid_y, grid_x] == 0:
                    grid[grid_y, grid_x] = 1
            
        
        elif continuous_clear:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            if 0 <= mouse_x < WINDOW_SIZE and 0 <= mouse_y < WINDOW_SIZE:
                grid_x = int(mouse_x // BLOCK_SIZE)
                grid_y = int(mouse_y // BLOCK_SIZE)
                
                grid[grid_y, grid_x] = 0
        
        # fill the background
        screen.fill(0x1e1e2e)
        
        # draw level
        for y in range(GRID_SIZE):
            for x in range(GRID_SIZE):
                color = grid_colors[grid_colors_map[y, x]]
                draw_x = x * BLOCK_SIZE
                draw_y = y * BLOCK_SIZE
                
                pygame.draw.rect(screen, color, (draw_x, draw_y, BLOCK_SIZE, BLOCK_SIZE))
        
        # drawing grid lines
        for i in range(1, GRID_SIZE):
            x = BLOCK_SIZE * i
            pygame.draw.aaline(screen, 0x1e1e2e, (x, 0), (x, WINDOW_SIZE))
        
        for i in range(1, GRID_SIZE):
            y = BLOCK_SIZE * i
            pygame.draw.aaline(screen, 0x1e1e2e, (0, y), (WINDOW_SIZE, y))
        
        for y in range(GRID_SIZE):
            for x in range(GRID_SIZE):
                if grid[y, x] == 1:
                    # draw a cross
                    top = y * BLOCK_SIZE + block_margin
                    left = x * BLOCK_SIZE + block_margin
                    bottom = top + BLOCK_SIZE - block_margin*2
                    right = left + BLOCK_SIZE - block_margin*2
                    
                    
                    color = 0x101010
                    # pygame.draw.aacircle(screen, 0x1e1e2e, (x * BLOCK_SIZE + H_BLOCK_SIZE, y * BLOCK_SIZE + H_BLOCK_SIZE), H_BLOCK_SIZE - 10)
                    pygame.draw.aaline(screen, color, (left, top), (right, bottom), 3)
                    pygame.draw.aaline(screen, color, (right, top), (left, bottom), 3)
                
                elif grid[y, x] == 2:
                    # draw a star
                    cx = x * BLOCK_SIZE + H_BLOCK_SIZE
                    cy = y * BLOCK_SIZE + H_BLOCK_SIZE
                    
                    x1 = cx
                    y1 = cy - H_BLOCK_SIZE + 14
                    
                    # pre-calculate the points
                    points: list[tuple[float, float]] = [];
                    for i in range(5):
                        angle = i/5 * math.tau
                        relative_x = x1 - cx
                        relative_y = y1 - cy
                        
                        new_x = relative_x * math.cos(angle) - relative_y * math.sin(angle) + cx
                        new_y = relative_x * math.sin(angle) + relative_y * math.cos(angle) + cy
                        
                        points.append((new_x, new_y))
                    
                    pygame.draw.aacircle(screen, 0x1e1e2e, (cx, cy), H_BLOCK_SIZE - 10)
                    
                    # draw the lines
                    for i in range(5):
                        i1 = (i + 2) % 5
                        pygame.draw.aaline(screen, 0xf9e2af, points[i], points[i1], 3)
                
                elif cover[y, x] > 0:
                    # draw a cross
                    top = y * BLOCK_SIZE + block_margin
                    left = x * BLOCK_SIZE + block_margin
                    bottom = top + BLOCK_SIZE - block_margin*2
                    right = left + BLOCK_SIZE - block_margin*2
                    
                    
                    color = 0x000000
                    # pygame.draw.aacircle(screen, 0x3e3e4e, (x * BLOCK_SIZE + H_BLOCK_SIZE, y * BLOCK_SIZE + H_BLOCK_SIZE), H_BLOCK_SIZE - 10)
                    pygame.draw.aaline(screen, color, (left, top), (right, bottom), 3)
                    pygame.draw.aaline(screen, color, (right, top), (left, bottom), 3)
        
        # check for win
        star_Xs = set()
        star_Ys = set()
        star_colors = set()
        for y in range(GRID_SIZE):
            for x in range(GRID_SIZE):
                if grid[y, x] == 2:
                    star_Xs.add(x)
                    star_Ys.add(y)
                    star_colors.add(grid_colors_map[y, x])
        
        if len(star_Xs) == GRID_SIZE and len(star_Ys) == GRID_SIZE and len(star_colors) == GRID_SIZE:
            # display victory text
            win_text_surface = pygame.font.Font("src/starstruck/IRANYekanX-ExtraBold.ttf", 60).render("Victory", True, 0xcdd6f4ff)
            screen.blit(win_text_surface, (WINDOW_SIZE*0.5 - win_text_surface.width*0.5, WINDOW_SIZE*0.5 - win_text_surface.height*0.5))
        
        pygame.display.flip()
        clock.tick(60)
