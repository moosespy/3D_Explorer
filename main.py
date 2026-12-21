import pygame as py
import sys
import os
import math
import random
py.init()
width = 500
height = 500
screen = py.display.set_mode((width, height))

fov = math.pi/3
num_rays = 100
delta_angle = fov/num_rays
scale = width//num_rays
tile = 64
vsmem = 10

p_x = 1.5 * tile
p_y = 1.5 * tile
p_z = 0.0
angle = 90 * math.pi/180
camera = 'exact'
camera_x = p_x
camera_y = p_y
camera_z = p_z
camera_angle = angle
vel_x, vel_y, vel_z = 0.0, 0.0, 0.0
on_ground = True
gravity = 0.01
proj_active = False

grid = [
    [ 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2 ],
    [ 2, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 1 ],
    [ 1, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 2 ],
    [ 2, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 1 ],
    [ 1, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 2 ],
    [ 2, 0, 0, 0, 0, 3, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3, 0, 0, 0, 0, 1 ],
    [ 1, 0, 0, 0, 0, 3, 2, 1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 5, 0, 0, 3, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 6, 0, 0, 3, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 7, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 8, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 9, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 3, 0, 0, 0, 0, 2 ],
    [ 1, 0, 0, 0, 0, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 3, 0, 0, 0, 0, 2 ],
    [ 2, 0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 0, 0, 0, 1 ],
    [ 1, 3, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 2 ],
    [ 2, 3, 3, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 1 ],
    [ 1, 3, 3, 3, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 3, 2 ],
    [ 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1 ]
]

barrier = [125, 125, 125]
glass = [50, 77, 126]
tire = [20, 20, 20]
body = [220, 40, 40]
p_body = [0, 0, 128]
dark = [140, 0, 0]
p_dark = [0, 0, 70]
gravel = [178, 90, 10]
floor3 = [255, 255, 255]
box = [42, 168, 201]
box_top = [255, 128, 0]
light = [255, 255, 180]
projectile_c = [128, 0, 128]

def draw_object_f(tire, body, dark, window, light):
    w, h = 64, 48
    surf = py.Surface((64, 48), py.SRCALPHA)
    py.draw.rect(surf, tire, (6, h - 14, 10, 14), border_radius=2)      # Left tire
    py.draw.rect(surf, tire, (w - 16, h - 14, 10, 14), border_radius=2) # Right tire
    py.draw.rect(surf, body, (8, h - 24, w - 16, 16), border_radius=4)  # Bumper/Hood
    py.draw.polygon(surf, dark, [(14, h - 24), (w - 14, h - 24), (w - 18, h - 38), (18, h - 38)]) # Cabin
    py.draw.polygon(surf, window, [(16, h - 25), (w - 16, h - 25), (w - 19, h - 36), (19, h - 36)]) # Windshield
    py.draw.rect(surf, light, (10, h - 20, 8, 5))                   # Left headlight
    py.draw.rect(surf, light, (w - 18, h - 20, 8, 5))               # Right headlight
    return surf
def draw_object_fl(tire, body, dark, window, light):
    w, h = 64, 48
    surf = py.Surface((64, 48), py.SRCALPHA)
    py.draw.ellipse(surf, tire, (10, h - 14, 12, 14))
    py.draw.ellipse(surf, tire, (w - 22, h - 16, 10, 12))
    py.draw.polygon(surf, body, [(8, h - 10), (w - 10, h - 14), (w - 8, h - 24), (12, h - 22)])
    py.draw.polygon(surf, dark, [(16, h - 22), (w - 16, h - 24), (w - 22, h - 36), (22, h - 36)])
    py.draw.polygon(surf, window, [(18, h - 23), (w - 26, h - 24), (w - 28, h - 34), (23, h - 34)])
    py.draw.rect(surf, light, (10, h - 19, 7, 5))
    return surf
def draw_object_l(tire, body, dark, window, light):
    w, h = 64, 48
    surf = py.Surface((64, 48), py.SRCALPHA)
    py.draw.rect(surf, body, (4, h - 22, w - 8, 14), border_radius=4)    # Side body
    py.draw.polygon(surf, dark, [(14, h - 22), (w - 12, h - 22), (w - 20, h - 35), (22, h - 35)]) # Roof
    py.draw.polygon(surf, window, [(18, h - 23), (w - 16, h - 23), (w - 22, h - 33), (24, h - 33)]) # Side windows
    py.draw.circle(surf, tire, (16, h - 8), 8)                           # Front wheel
    py.draw.circle(surf, tire, (w - 16, h - 8), 8)                       # Rear wheel
    return surf
def draw_object_bl(tire, body, dark, window, light):
    w, h = 64, 48
    surf = py.Surface((64, 48), py.SRCALPHA)
    py.draw.ellipse(surf, tire, (10, h - 14, 12, 14))
    py.draw.ellipse(surf, tire, (w - 22, h - 16, 10, 12))
    py.draw.polygon(surf, body, [(8, h - 10), (w - 10, h - 14), (w - 8, h - 24), (12, h - 22)])
    py.draw.polygon(surf, dark, [(16, h - 22), (w - 16, h - 24), (w - 22, h - 36), (22, h - 36)])
    py.draw.rect(surf, light, (10, h - 19, 8, 5))  
    return surf
def draw_object_b(tire, body, dark, window, light):
    w, h = 64, 48
    surf = py.Surface((64, 48), py.SRCALPHA)
    py.draw.rect(surf, tire, (6, h - 14, 10, 14), border_radius=2)
    py.draw.rect(surf, tire, (w - 16, h - 14, 10, 14), border_radius=2)
    py.draw.rect(surf, body, (8, h - 24, w - 16, 16), border_radius=4)
    py.draw.polygon(surf, dark, [(14, h - 24), (w - 14, h - 24), (w - 18, h - 38), (18, h - 38)])
    py.draw.polygon(surf, window, [(17, h - 26), (w - 17, h - 26), (w - 20, h - 36), (20, h - 36)]) # Rear glass
    py.draw.rect(surf, light, (10, h - 20, 10, 5))                     # Left taillight
    py.draw.rect(surf, light, (w - 20, h - 20, 10, 5))  
    return surf
def draw_player_f(tire, body, dark, window, light):
    w, h = 64, 48
    surf = py.Surface((64, 48), py.SRCALPHA)
    py.draw.rect(surf, tire, (6, h - 14, 10, 14), border_radius=2)      # Left tire
    py.draw.rect(surf, tire, (w - 16, h - 14, 10, 14), border_radius=2) # Right tire
    py.draw.rect(surf, body, (8, h - 24, w - 16, 16), border_radius=4)  # Bumper/Hood
    py.draw.polygon(surf, dark, [(14, h - 24), (w - 14, h - 24), (w - 18, h - 38), (18, h - 38)]) # Cabin
    py.draw.polygon(surf, window, [(16, h - 25), (w - 16, h - 25), (w - 19, h - 36), (19, h - 36)]) # Windshield
    py.draw.rect(surf, light, (10, h - 20, 8, 5))                   # Left headlight
    py.draw.rect(surf, light, (w - 18, h - 20, 8, 5))               # Right headlight
    return surf
def draw_player_b(tire, body, dark, window, light):
    w, h = 64, 48
    surf = py.Surface((64, 48), py.SRCALPHA)
    py.draw.rect(surf, tire, (6, h - 14, 10, 14), border_radius=2)
    py.draw.rect(surf, tire, (w - 16, h - 14, 10, 14), border_radius=2)
    py.draw.rect(surf, body, (8, h - 24, w - 16, 16), border_radius=4)
    py.draw.polygon(surf, dark, [(14, h - 24), (w - 14, h - 24), (w - 18, h - 38), (18, h - 38)])
    py.draw.polygon(surf, window, [(17, h - 26), (w - 17, h - 26), (w - 20, h - 36), (20, h - 36)]) # Rear glass
    py.draw.rect(surf, light, (10, h - 20, 10, 5))                     # Left taillight
    py.draw.rect(surf, light, (w - 20, h - 20, 10, 5))  
    return surf
def draw_projectile(projectile_c):
    w, h = 10, 10
    surf = py.Surface((10, 10), py.SRCALPHA)
    py.draw.polygon(surf, projectile_c, ((0, 5), (5, 0), (10, 5), (5, 10)))
    return surf
object_f = draw_object_f(tire, body, dark, glass, light)
object_fl = draw_object_fl(tire, body, dark, glass, light)
object_l = draw_object_l(tire, body, dark, glass, light)
object_bl = draw_object_bl(tire, body, dark, glass, light)
object_b = draw_object_b(tire, body, dark, glass, light)
object_br = py.transform.flip(object_bl, True, False)
object_r = py.transform.flip(object_l, True, False)
object_fr = py.transform.flip(object_fl, True, False)
player_f = draw_player_f(tire, p_body, p_dark, glass, light)
player_b = draw_player_b(tire, p_body, p_dark, glass, light)
proj = draw_projectile(projectile_c)
grid_checkpoints = [
    [4.5, 3.5],
    [11, 1.5],
    [19.5, 3.5],
    [19.5, 20.5], 
    [4.5, 20.5]
]
objects = [
    {
        'x': 2.5 * tile,
        'vel_x': 0.0,
        'y': 4.5 * tile,
        'vel_y': 0.0,
        'z': 0.0,
        'vel_z': 0.0,
        'angle': 0.0 * math.pi/180.0,
        'job': 'Go around',
        'checkpoints': 0,
        'speed': 2,
        'on_ground': True,
        'sprites': [object_f, object_fl, object_l, object_bl, object_b, object_br, object_r, object_fr],
    },
    {
        'x': 20.5 * tile,
        'vel_x': 0.0,
        'y': 20.5 * tile,
        'vel_y': 0.0,
        'z': 0.0,
        'vel_z': 0.0,
        'angle': 0.0 * math.pi/180.0,
        'job': 'Jump',
        'checkpoints': 0,
        'speed': 2,
        'on_ground': True,
        'sprites': [object_f, object_fl, object_l, object_bl, object_b, object_br, object_r, object_fr],
    },
    {
        'x': 19.5 * tile,
        'vel_x': 0.0,
        'y': 19.5 * tile,
        'vel_y': 0.0,
        'z': 0.0,
        'vel_z': 0.0,
        'angle': 0.0 * math.pi/180.0,
        'job': 'Follow',
        'checkpoints': 0,
        'speed': 2,
        'on_ground': True,
        'sprites': [object_f, object_fl, object_l, object_bl, object_b, object_br, object_r, object_fr],
    },
    {
        'x': p_x,
        'vel_x': 0.0,
        'y': p_y,
        'vel_y': 0.0,
        'z': p_z,
        'vel_z': 0.0,
        'angle': 0.0 * math.pi/180.0,
        'job': 'Player',
        'checkpoints': 0,
        'speed': 2,
        'on_ground': True,
        'sprites': [player_b, player_f],
    },
    {
        'x': p_x,
        'vel_x': 0.0,
        'y': p_y,
        'vel_y': 0.0,
        'z': p_z,
        'vel_z': 0.0,
        'angle': angle,
        'job': 'Projectile',
        'checkpoints': 0,
        'speed': 2,
        'on_ground': True,
        'sprites': [proj],
    },
]
floor_types = {
    3:(gravel, gravel, 0.0),
    4:(floor3, floor3, 0.0),
    5:(box, box_top, 0.3),
    6:(box, box_top, 0.6),
    7:(box, box_top, 0.9),
    8:(box, box_top, 1.2),
    9:(box, box_top, 1.5)
}
def raycast(screen, p_angle, p_x, p_y, p_z):
    wall_distances = []
    start_angle = p_angle - fov / 2
    draw_queue = []
    for ray in range(num_rays):
        angle = start_angle + ray * delta_angle
        sin_a = math.sin(angle)
        cos_a = math.cos(angle)
        wall_distance = float('inf')
        cos_diff = math.cos(p_angle - angle)
        last_floor_y = height
        last_col, last_row = -1, -1
        for depth in range(1, round(width), vsmem):
            target_x = p_x + depth * cos_a
            target_y = p_y + depth * sin_a
            col = int(target_x // tile)
            row = int(target_y // tile)
            cell = grid[row][col]
            if last_col != col or last_row != row:
                side_color = True
            else:
                side_color = False
            wall_distance = depth * cos_diff
            cdepth = depth * cos_diff
            color_adjust = 3
            proj_height = (tile * height) / (cdepth+0.0001)
            z_offset = proj_height * p_z
            floor_y = int(z_offset + (height + proj_height) // 2)
            if cell in floor_types:
                f_color, f_color2, f_height = floor_types[cell]
                surface_y = int(floor_y - (proj_height * f_height))
                if side_color:
                    color = (
                        int(max(f_color[0] - (cdepth/color_adjust), 0)), 
                        int(max(f_color[1] - (cdepth/color_adjust), 0)), 
                        int(max(f_color[2] - (cdepth/color_adjust), 0))
                    )
                else:
                    color = (
                        int(max(f_color2[0] - (cdepth/color_adjust), 0)), 
                        int(max(f_color2[1] - (cdepth/color_adjust), 0)), 
                        int(max(f_color2[2] - (cdepth/color_adjust), 0))
                    )
                rect = (
                    ray * scale,
                    surface_y, 
                    scale + 1, 
                    last_floor_y - surface_y
                )
                if surface_y < last_floor_y:
                    draw_queue.append((color, rect))
            else: 
                surface_y = floor_y
            if cell == 1:
                color = (
                    int(max(barrier[0] - (cdepth/color_adjust), 0)), 
                    int(max(barrier[1] - (cdepth/color_adjust), 0)), 
                    int(max(barrier[2] - (cdepth/color_adjust), 0))
                )
                rect = (
                    ray * scale, 
                    int((height - proj_height) // 2 + z_offset), 
                    scale + 1, 
                    proj_height
                )
                draw_queue.append((color, rect))
                break
            elif cell == 2:
                color = (
                    int(max(glass[0] - (cdepth/color_adjust), 0)), 
                    int(max(glass[1] - (cdepth/color_adjust), 0)), 
                    int(max(glass[2] - (cdepth/color_adjust), 0))
                )
                rect = (
                    ray * scale, 
                    int((height - proj_height) // 2 + z_offset), 
                    scale + 1, 
                    proj_height
                )
                draw_queue.append((color, rect))
                break       
            if surface_y < last_floor_y:
                last_floor_y = surface_y  
            last_col, last_row = col, row
        for color, rect in reversed(draw_queue):
            screen.fill(color, rect)
        draw_queue.clear()
        wall_distances.append(wall_distance)
    return wall_distances

def render_objects(screen, p_x, p_y, p_z, p_angle, objects, wall_distances):
    visible_objects = []
    for o in objects:
        dx = o['x'] - p_x
        dy = o['y'] - p_y
        dist = math.hypot(dx, dy)
        visible_objects.append((dist, o, dx, dy))
    proj_coeff = tile * height
    visible_objects.sort(key=lambda item: item[0], reverse=True)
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
        z_offset = proj_height * (p_z - o['z'])
        sprite_h = int(proj_height * 0.5)
        sprite_w = int(sprite_h * (o['sprites'][0].get_width() / o['sprites'][0].get_height()))
        
        if sprite_w <= 0 or sprite_h <= 0:
            continue
        if o['job'] != 'Player':
            num_angles = len(o['sprites'])
            view_angle = math.atan2(-dy, -dx)
            rel_angle = (view_angle - o['angle']) % (2 * math.pi)
            slice_size = (2 * math.pi) / num_angles
            sprite_idx = int((rel_angle + slice_size / 2) % (2 * math.pi) / slice_size)
            chosen_sprite = o['sprites'][sprite_idx]
        elif camera == 'behind':
            chosen_sprite = o['sprites'][0]
        else:
            chosen_sprite = o['sprites'][1]
        scaled_sprite = py.transform.scale(chosen_sprite, (sprite_w, sprite_h))
        floor_y = height//2 + proj_height / 2
        draw_x = int(screen_x - sprite_w / 2)
        draw_y = int(floor_y - sprite_h + z_offset)

        for stripe in range(sprite_w):
            px = draw_x + stripe
            if 0 <= px < width:
                ray_idx = int(num_rays * px / width)
                if 0 <= ray_idx < len(wall_distances) and perp_dist < wall_distances[ray_idx]:
                    screen.blit(scaled_sprite, (px, draw_y), (stripe, 0, 1, sprite_h))

clock = py.time.Clock()
run = True
while run:
    screen.fill((0, 0, 0))
    for event in py.event.get():
        if event.type == py.QUIT:
            run = False
    wall_distances = raycast(screen, camera_angle, camera_x, camera_y, camera_z)
    cell = grid[int(p_y/tile)][int(p_x/tile)]
    render_objects(screen, camera_x, camera_y, camera_z, camera_angle, objects, wall_distances)
    keys = py.key.get_pressed()
    vel_x = 0
    vel_y = 0
    vel_z -= gravity
    p_z += vel_z
    r = 2
    foot_cells = (
        grid[int((p_y - r) // tile)][int((p_x - r) // tile)],
        grid[int((p_y - r) // tile)][int((p_x + r) // tile)],
        grid[int((p_y + r) // tile)][int((p_x - r) // tile)],
        grid[int((p_y + r) // tile)][int((p_x + r) // tile)]
    )
    ground_z = max((floor_types[cell][2] if cell in floor_types else 0.0) for cell in foot_cells)
    if p_z <= ground_z and vel_z <= 0:
        vel_z = 0.0
        p_z = ground_z
        on_ground = True
    else:
        on_ground = False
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
    if keys[py.K_SPACE] and on_ground:
        on_ground = False
        vel_z = 0.15
    next_cell_x = grid[int(p_y//tile)][int((p_x+vel_x+dx)//tile)]
    next_cell_y = grid[int((p_y+vel_y+dy)//tile)][int(p_x//tile)]
    next_height_x = floor_types[next_cell_x][2] if next_cell_x in floor_types else 0.0
    next_height_y = floor_types[next_cell_y][2] if next_cell_y in floor_types else 0.0
    if next_cell_x not in (1, 2) and not (next_cell_x in floor_types and p_z < next_height_x):
        p_x += vel_x
    if next_cell_y not in (1, 2) and not (next_cell_y in floor_types and p_z < next_height_y):
        p_y += vel_y
    if camera == 'exact':
        camera_x = p_x
        camera_y = p_y
        camera_z = p_z
        camera_angle = angle
    elif camera == 'behind':
        camera_z = p_z + 0.2
        camera_angle = angle
        for i in range(46):
            row = int(camera_y // tile)
            col = int(camera_x // tile)
            camera_cell = grid[row][col]
            if not (0 <= row < len(grid) and 0 <= col < len(grid[0])):
                continue
            camera_x = p_x - (50 - i) * dx
            camera_y = p_y - (50 - i) * dy
            cell_h = floor_types[camera_cell][2] if camera_cell in floor_types else 0.0
            if camera_cell not in (1, 2) and cell_h <= camera_z:
                break
    elif camera == 'front':
        camera_z = p_z
        camera_angle = angle + 180 * math.pi/180
        i = 0
        for i in range(46):
            row = int(camera_y // tile)
            col = int(camera_x // tile)
            camera_cell = grid[row][col]
            if not (0 <= row < len(grid) and 0 <= col < len(grid[0])):
                continue
            camera_x = p_x + (50 - i) * dx
            camera_y = p_y + (50 - i) * dy
            cell_h = floor_types[camera_cell][2] if camera_cell in floor_types else 0.0
            if camera_cell not in (1, 2) and cell_h <= camera_z:
                break
    if keys[py.K_1]:
        camera = 'exact'
    elif keys[py.K_2]:
        camera = 'behind'
    elif keys[py.K_3]:
        camera = 'front'

    for o in objects:
        if o['job'] == 'Go around':
            o['vel_x'] = (grid_checkpoints[o['checkpoints']][0]*tile - o['x'])/100
            o['vel_y'] = (grid_checkpoints[o['checkpoints']][1]*tile - o['y'])/100
            o['angle'] = math.atan2(o['vel_y'], o['vel_x'])
            next_cell_x = grid[int(o['y']//tile)][int((o['x']+o['vel_x']*o['speed'])//tile)]
            next_cell_y = grid[int((o['y']+o['vel_y']*o['speed'])//tile)][int(o['x']//tile)]
            if next_cell_x in (0, 3, 4):
                o['x'] += o['vel_x'] * o['speed']
            else:
                o['angle'] += 90 * math.pi/180.0
            if next_cell_y in (0, 3, 4):
                o['y'] +=o['vel_y']* o['speed']
            else:
                o['angle'] += 90 * math.pi/180.0
            if abs(o['x'] - grid_checkpoints[o['checkpoints']][0] * tile) < 0.3 * tile and abs(o['y'] - grid_checkpoints[o['checkpoints']][1] * tile) < 0.3 * tile:
                if o['checkpoints'] < len(grid_checkpoints) - 1:
                    o['checkpoints'] += 1
                else:
                    o['checkpoints'] = 0
        elif o['job'] == 'Jump':
            o['vel_z'] -= gravity
            if o['z'] <= 0.0:
                o['z'] = 0.0
                o['vel_z'] = 0.0
                o['on_ground'] = True
            if o['on_ground']:
                o['on_ground'] = False
                o['vel_z'] = 0.15
            o['z'] += o['vel_z']
        elif o['job'] == 'Follow':
            o['vel_x'] = (p_x - o['x'])/100
            o['vel_y'] = (p_y - o['y'])/100
            o['angle'] = math.atan2(o['vel_y'], o['vel_x'])
            next_cell_x = grid[int(o['y']//tile)][int((o['x']+o['vel_x']*o['speed'])//tile)]
            next_cell_y = grid[int((o['y']+o['vel_y']*o['speed'])//tile)][int(o['x']//tile)]
            if next_cell_x in (0, 3, 4):
                o['x'] += o['vel_x'] * o['speed']
            else:
                o['angle'] += 90 * math.pi/180.0
            if next_cell_y in (0, 3, 4):
                o['y'] +=o['vel_y']* o['speed']
            else:
                o['angle'] += 90 * math.pi/180.0
        elif o['job'] == 'Player':
            o['x'] = p_x
            o['y'] = p_y
            o['z'] = p_z
        elif o['job'] == 'Projectile':
            if keys[py.K_p] and not proj_active:
                proj_active = True
                proj_bounces = 0
                o['z'] = p_z
                o['x'] = p_x
                o['y'] = p_y
                o['vel_x'] = dx
                o['vel_y'] = dy
            elif proj_active:
                step_x = o['vel_x'] * o['speed']
                step_y = o['vel_y'] * o['speed']
                gx = int((o['x'] + step_x) // tile)
                gy = int(o['y'] // tile)
                if 0 <= gy < len(grid) and 0 <= gx < len(grid[0]) and grid[gy][gx] not in (1, 2):
                    o['x'] += step_x
                else:
                    o['vel_x'] *= -1
                    proj_bounces += 1

                gx = int((o['x']) // tile)
                gy = int((o['y'] + step_y) // tile)
                if 0 <= gy < len(grid) and 0 <= gx < len(grid[0]) and grid[gy][gx] not in (1, 2):
                    o['x'] += step_x
                else:
                    o['vel_y'] *= -1
                    proj_bounces += 1
                if proj_bounces > 3:
                    proj_active = False
    dt = min(clock.tick(60) / 1000, 0.05)
    py.display.update()

py.quit()
sys.exit()