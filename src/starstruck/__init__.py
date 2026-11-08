import math

import pygame


def main() -> None:
    pygame.init()
    
    WIDTH = 800
    HEIGHT = 800
    GRID_W = 10
    GRID_H = 10
    
    block_w = WIDTH / GRID_W
    block_h = HEIGHT / GRID_H
    
    row = [0] * GRID_W
    grid = [row.copy() for _ in range(GRID_H)]
    
    grid_colors_map = [
        [0, 0, 0, 0, 0, 0, 0, 8, 9, 9],
        [0, 0, 0, 0, 0, 0, 8, 8, 8, 9],
        [0, 0, 6, 0, 6, 5, 8, 5, 8, 9],
        [0, 1, 6, 6, 6, 5, 5, 5, 7, 9],
        [0, 1, 7, 7, 7, 7, 7, 7, 7, 7],
        [1, 1, 3, 7, 3, 4, 7, 4, 7, 7],
        [1, 1, 3, 7, 3, 4, 7, 4, 7, 7],
        [1, 1, 3, 3, 3, 4, 4, 4, 7, 7],
        [1, 1, 1, 1, 1, 2, 2, 2, 7, 7],
        [1, 1, 1, 1, 1, 1, 2, 2, 2, 7],
    ]
    grid_colors = [0xb4befe, 0xf38ba8, 0x94e2d5, 0x6c7086, 0xfab387, 0xf9e2af, 0xeba0ac, 0x89b4fa, 0xf5e0dc, 0xa6e3a1]
    
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    
    block_margin_ratio = 0.3
    block_margin = block_w * block_margin_ratio
    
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
                    for i in range(GRID_H):
                        for j in range(GRID_W):
                            grid[i][j] = 0
            
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    continuous_cross = False
                
                elif event.button == 3:
                    continuous_clear = False
                    
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    mouse_x, mouse_y = event.pos
                    grid_x = int(mouse_x // block_w)
                    grid_y = int(mouse_y // block_h)
                    
                    if grid[grid_y][grid_x] == 0:
                        continuous_cross = True
                    
                    grid[grid_y][grid_x] = (grid[grid_y][grid_x] + 1) % 3
                
                elif event.button == 3:
                    mouse_x, mouse_y = event.pos
                    grid_x = int(mouse_x // block_w)
                    grid_y = int(mouse_y // block_h)
                    
                    if grid[grid_y][grid_x] == 1:
                        continuous_clear = True
                    
                    grid[grid_y][grid_x] = 0
                    
        
        if continuous_cross:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            if 0 <= mouse_x < WIDTH and 0 <= mouse_y < HEIGHT:
                grid_x = int(mouse_x // block_w)
                grid_y = int(mouse_y // block_h)
                
                if grid[grid_y][grid_x] == 0:
                    grid[grid_y][grid_x] = 1
            
        
        elif continuous_clear:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            if 0 <= mouse_x < WIDTH and 0 <= mouse_y < HEIGHT:
                grid_x = int(mouse_x // block_w)
                grid_y = int(mouse_y // block_h)
                
                grid[grid_y][grid_x] = 0
        
        # fill the background
        screen.fill(0x1e1e2e)
        
        # draw level
        for y in range(GRID_H):
            for x in range(GRID_W):
                color = grid_colors[grid_colors_map[y][x]]
                draw_x = x * block_w
                draw_y = y * block_h
                
                pygame.draw.rect(screen, color, (draw_x, draw_y, block_w, block_h))
        
        # drawing grid lines
        for i in range(1, GRID_W):
            x = block_w * i
            pygame.draw.aaline(screen, 0x1e1e2e, (x, 0), (x, HEIGHT))
        
        for i in range(1, GRID_H):
            y = block_h * i
            pygame.draw.aaline(screen, 0x1e1e2e, (0, y), (WIDTH, y))
        
        for y in range(GRID_H):
            for x in range(GRID_W):
                if grid[y][x] == 1:
                    # draw a cross
                    top = y * block_h + block_margin
                    left = x * block_w + block_margin
                    bottom = top + block_h - block_margin*2
                    right = left + block_w - block_margin*2
                    
                    
                    color = 0xf38ba8
                    pygame.draw.aacircle(screen, 0x1e1e2e, (x * block_w + block_w*0.5, y * block_h + block_h*0.5), block_w*0.5 - 10)
                    pygame.draw.aaline(screen, color, (left, top), (right, bottom), 3)
                    pygame.draw.aaline(screen, color, (right, top), (left, bottom), 3)
                
                elif grid[y][x] == 2:
                    # draw a star
                    cx = x * block_w + block_w * 0.5
                    cy = y * block_h + block_h * 0.5
                    
                    x1 = cx
                    y1 = cy - block_w * 0.5 + 14
                    
                    # pre-calculate the points
                    points: list[tuple[float, float]] = [];
                    for i in range(5):
                        angle = i/5 * math.tau
                        relative_x = x1 - cx
                        relative_y = y1 - cy
                        
                        new_x = relative_x * math.cos(angle) - relative_y * math.sin(angle) + cx
                        new_y = relative_x * math.sin(angle) + relative_y * math.cos(angle) + cy
                        
                        points.append((new_x, new_y))
                    
                    pygame.draw.aacircle(screen, 0x1e1e2e, (cx, cy), block_w*0.5 - 10)
                    
                    # draw the lines
                    for i in range(5):
                        i1 = (i + 2) % 5
                        pygame.draw.aaline(screen, 0xf9e2af, points[i], points[i1], 3)
        
        # check for win
        star_Xs = set()
        star_Ys = set()
        star_colors = set()
        for y in range(GRID_H):
            for x in range(GRID_W):
                if grid[y][x] == 2:
                    star_Xs.add(x)
                    star_Ys.add(y)
                    star_colors.add(grid_colors_map[y][x])
        
        if len(star_Xs) == GRID_W and len(star_Ys) == GRID_H and len(star_colors) == 10:
            # display victory text
            win_text_surface = pygame.font.Font("src/starstruck/IRANYekanX-ExtraBold.ttf", 60).render("Victory", True, 0x11111b)
            screen.blit(win_text_surface, (WIDTH*0.5 - win_text_surface.width*0.5, HEIGHT*0.5 - win_text_surface.height*0.5))
        
        pygame.display.flip()
        clock.tick(60)
