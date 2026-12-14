import pygame as py
import sys
import math
import random
py.init()
width = 500
height = 500
screen = py.display.set_mode((width, height))

fov = math.pi/3
num_rays = 120
delta_angle = fov/num_rays
scale = width//num_rays
tile = 64
vsmem = 10

grid = [
    [1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1],
    [1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1]
]

wall = [125, 125, 125]

def raycast(screen, p_angle, p_x, p_y):
    wall_distances = []
    start_angle = p_angle - fov / 2
    for ray in range(num_rays):
        angle = start_angle + ray * delta_angle
        sin_a = math.sin(angle)
        cos_a = math.cos(angle)
        wall_distance = float('inf')
        cos_diff = math.cos(p_angle - angle)
        last_floor_y = height
        for depth in range(1, round(width), vsmem):
            target_x = p_x + depth * cos_a
            target_y = p_y + depth * sin_a
            col = int(target_x // tile)
            row = int(target_y // tile)
            cell = grid[row][col]
            if cell == 0:
                continue
            wall_distance = depth * cos_diff
            cdepth = depth * cos_diff
            color_adjust = 3
            proj_height = min(height, (tile * height) / (cdepth+0.0001))
            floor_y = int((height + proj_height) // 2)
            if cell == 1:
                py.draw.rect(screen, (int(max(wall[0] - (cdepth/color_adjust), 0)), int(max(wall[1] - (cdepth/color_adjust), 0)), int(max(wall[2] - (cdepth/color_adjust), 0))), (ray * scale, (height - proj_height) // 2, scale + 1, proj_height))
                break
            elif cell == 2:
                py.draw.rect(screen, (int(max(wall_2[0] - (cdepth/color_adjust), 0)), int(max(wall_2[1] - (cdepth/color_adjust), 0)), int(max(wall_2[2] - (cdepth/color_adjust), 0))), (ray * scale, (height - proj_height) // 2, scale + 1, proj_height))
                break
            elif cell == 3:
                if floor_y < last_floor_y:
                    py.draw.rect(screen, (int(max(gravel[0] - (cdepth/color_adjust), 0)), int(max(gravel[1] - (cdepth/color_adjust), 0)), int(max(gravel[2] - (cdepth/color_adjust), 0))), (ray * scale, floor_y, scale + 1, last_floor_y - floor_y))
            elif cell == 4:
                if floor_y < last_floor_y:
                    py.draw.rect(screen, (int(max(finish[0] - (cdepth/color_adjust), 0)), int(max(finish[1] - (cdepth/color_adjust), 0)), int(max(finish[2] - (cdepth/color_adjust), 0))), (ray * scale, floor_y, scale + 1, last_floor_y - floor_y))
            if floor_y < last_floor_y:
                last_floor_y = floor_y            
        wall_distances.append(wall_distance)
    return wall_distances

p_x = 1.5 * tile
p_y = 1.5 * tile
angle = 0 * math.pi/180

clock = py.time.Clock()
run = True
while run:
    for event in py.event.get():
        if event.type == py.QUIT:
            run = False
    wall_distances = raycast(screen, angle, p_x, p_y)

    keys = py.key.get_pressed()
    dt = min(clock.tick(60) / 1000, 0.05)
    py.display.update()

py.quit()
sys.exit()