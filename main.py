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
    [ 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2 ],
    [ 2, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1 ],
    [ 1, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 2 ],
    [ 2, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1 ],
    [ 1, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 2 ],
    [ 2, 0, 0, 0, 0, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 0, 0, 0, 0, 1 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 0, 0, 0, 0, 2 ],
    [ 2, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 1 ],
    [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 2 ],
    [ 2, 3, 3, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 1 ],
    [ 1, 3, 3, 3, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1 ]
]

barrier = [125, 125, 125]
glass = [50, 77, 126]
dark = [20, 20, 20]
gravel = [0, 0, 0]
floor3 = [255, 255, 255]


def draw_planet_f(color1, color2):
    surf = py.Surface((64, 64), py.SRCALPHA)
    py.draw.ellipse(surf, color1, (0, 0, 64, 64))
    py.draw.rect(surf, color2, (20, 20, 20, 20))
    return surf
def draw_planet_fl(color1, color2):
    surf = py.Surface((64, 64), py.SRCALPHA)
    py.draw.ellipse(surf, color2, (0, 0, 64, 64))
    return surf
def draw_planet_l(color1, color2):
    surf = py.Surface((64, 64), py.SRCALPHA)
    py.draw.ellipse(surf, color1, (0, 0, 64, 64))
    py.draw.polygon(surf, color2, ((0, 0), (0, 64), (32, 32)))
    return surf
def draw_planet_bl(color1, color2):
    surf = py.Surface((64, 64), py.SRCALPHA)
    py.draw.ellipse(surf, color2, (0, 0, 64, 64))
    return surf
def draw_planet_b(color1, color2):
    surf = py.Surface((64, 64), py.SRCALPHA)
    py.draw.ellipse(surf, color1, (0, 0, 64, 64))
    return surf
planet_f = draw_planet_f(glass, dark)
planet_fl = draw_planet_fl(glass, dark)
planet_l = draw_planet_l(glass, dark)
planet_bl = draw_planet_bl(glass, dark)
planet_b = draw_planet_b(glass, dark)
planet_br = py.transform.flip(planet_bl, True, False)
planet_r = py.transform.flip(planet_l, True, False)
planet_fr = py.transform.flip(planet_fl, True, False)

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
                py.draw.rect(screen, (int(max(barrier[0] - (cdepth/color_adjust), 0)), int(max(barrier[1] - (cdepth/color_adjust), 0)), int(max(barrier[2] - (cdepth/color_adjust), 0))), (ray * scale, (height - proj_height) // 2, scale + 1, proj_height))
                break
            elif cell == 2:
                py.draw.rect(screen, (int(max(glass[0] - (cdepth/color_adjust), 0)), int(max(glass[1] - (cdepth/color_adjust), 0)), int(max(glass[2] - (cdepth/color_adjust), 0))), (ray * scale, (height - proj_height) // 2, scale + 1, proj_height))
                break
            elif cell == 3:
                if floor_y < last_floor_y:
                    py.draw.rect(screen, (int(max(gravel[0] - (cdepth/color_adjust), 0)), int(max(gravel[1] - (cdepth/color_adjust), 0)), int(max(gravel[2] - (cdepth/color_adjust), 0))), (ray * scale, floor_y, scale + 1, last_floor_y - floor_y))
            elif cell == 4:
                if floor_y < last_floor_y:
                    py.draw.rect(screen, (int(max(floor3[0] - (cdepth/color_adjust), 0)), int(max(floor3[1] - (cdepth/color_adjust), 0)), int(max(floor3[2] - (cdepth/color_adjust), 0))), (ray * scale, floor_y, scale + 1, last_floor_y - floor_y))
            if floor_y < last_floor_y:
                last_floor_y = floor_y            
        wall_distances.append(wall_distance)
    return wall_distances

objects = [
    {
        'x': 2.5 * tile, 
        'y': 4.5 * tile,
        'angle': 180.0 * math.pi/180.0,
        'speed': 1,
        'sprites': [planet_f, planet_fl, planet_l, planet_bl, planet_b, planet_br, planet_r, planet_fr],
    }
]

def render_objects(screen, p_x, p_y, p_angle, objects, wall_distances):
    visible_objects = []
    for o in objects:
        dx = o['x'] - p_x
        dy = o['y'] - p_y
        dist = math.hypot(dx, dy)
        visible_objects.append((dist, o, dx, dy))
    proj_coeff = tile * height
    for dist, o, dx, dy in visible_objects:
        if dist < 1:
            continue
        angle_to_object = math.atan2(dy, dx)
        angle_diff = (angle_to_object - p_angle + math.pi) % (2 * math.pi) - math.pi
        
        if abs(angle_diff) > (fov / 2) + 0.3:
            continue

        screen_x = (0.5 + angle_diff / fov) * width
        perp_dist = dist * math.cos(angle_diff)
        proj_height = proj_coeff / (perp_dist + 0.0001)

        sprite_h = int(proj_height * 0.5)
        sprite_w = int(sprite_h * (o['sprites'][0].get_width() / o['sprites'][0].get_height()))
        
        if sprite_w <= 0 or sprite_h <= 0:
            continue

        num_angles = len(o['sprites'])
        view_angle = math.atan2(-dy, -dx)
        rel_angle = (view_angle - o['angle']) % (2 * math.pi)

        slice_size = (2 * math.pi) / num_angles
        sprite_idx = int((rel_angle + slice_size / 2) % (2 * math.pi) / slice_size)
        chosen_sprite = o['sprites'][sprite_idx]
        scaled_sprite = py.transform.scale(chosen_sprite, (sprite_w, sprite_h))
        floor_y = height//2 + proj_height / 2
        draw_x = int(screen_x - sprite_w / 2)
        draw_y = int(floor_y - sprite_h)

        for stripe in range(sprite_w):
            px = draw_x + stripe
            if 0 <= px < width:
                ray_idx = int(px // scale)
                if 0 <= ray_idx < len(wall_distances) and perp_dist < wall_distances[ray_idx]:
                    screen.blit(scaled_sprite, (px, draw_y), (stripe, 0, 1, sprite_h))

p_x = 1.5 * tile
p_y = 1.5 * tile
angle = 90 * math.pi/180

clock = py.time.Clock()
run = True
while run:
    screen.fill((0, 0, 0))
    for event in py.event.get():
        if event.type == py.QUIT:
            run = False
    wall_distances = raycast(screen, angle, p_x, p_y)
    cell = grid[int(p_y/tile)][int(p_x/tile)]
    render_objects(screen, p_x, p_y, angle, objects, wall_distances)
    keys = py.key.get_pressed()
    vel_x = 0
    vel_y = 0
    dx = math.cos(angle) * 2
    dy = math.sin(angle) * 2
    if keys[py.K_UP]:
        vel_x = dx
        vel_y = dy
    if keys[py.K_DOWN]:
        vel_x = -dx
        vel_y = -dy
    if keys[py.K_LEFT]:
        angle -= 1 * math.pi/180
    if keys[py.K_RIGHT]:
        angle += 1 * math.pi/180
    next_cell_x = grid[int(p_y//tile)][int((p_x+vel_x+dx)//tile)]
    next_cell_y = grid[int((p_y+vel_y+dy)//tile)][int(p_x//tile)]
    if next_cell_x not in (1, 2):
        p_x += vel_x
    if next_cell_y not in (1, 2):
        p_y += vel_y
    for o in objects:
        odx = math.cos(o['angle'])
        ody = math.sin(o['angle'])
        next_cell_x = grid[int(o['y']//tile)][int((o['x']+odx*o['speed'])//tile)]
        next_cell_y = grid[int((o['y']+ody*o['speed'])//tile)][int(o['x']//tile)]
        if next_cell_x not in (1, 2):
            o['x'] += odx * o['speed']
        else:
            o['angle'] = random.randint(0, 360) * math.pi/180.0
        if next_cell_y not in (1, 2):
            o['y'] += ody * o['speed']
        else:
            o['angle'] = random.randint(0, 360) * math.pi/180.0
    dt = min(clock.tick(60) / 1000, 0.05)
    py.display.update()

py.quit()
sys.exit()