# 3D_Explorer
This is a 3D project made in pygame, and the goal for me was to figure out what things I could implement in 3D, so that I have a wider variety of utilities to implement in future projects.

For anyone viewing, they can walk around and see what I have created, I guess!

## Player Controls
Use arrow keys to move and space to jump. Press 1, 2, or 3 to change camera angles.

## Raycasting
### How it works
A raycaster converts 2d maps into 3d visuals. The raycaster will look at a map, which is a list of lists like this: raycaster looks at a map, which is a list of lists like this:

[1, 2, 1, 2, 1, 2, 1, 2, 1],

[2, 3, 0, 0, 0, 0, 0, 3, 1],

[1, 3, 0, 0, 2, 1, 0, 0, 1],

[2, 1, 2, 0, 0, 2, 0, 0, 1],

[1, 2, 0, 0, 1, 1, 4, 4, 1],

[2, 0, 0, 0, 0, 0, 0, 0, 1],

[1, 1, 1, 1, 1, 1, 1, 1, 1]

This map is converted into a coordinate list, with each number being a chunk of the map. For example, in this map (1.5, 1.5) would be in the exact middle of the topleft 3, and (6.5, 4.5) would be the leftmost 4.

Once you have a coordinate list, the player's x and y is set somewhere in this map. Essentially, they are a single dot facing a certain angle. Fron this dot, a number of rays are sent out evenly spaced across a 60 degree field of view, moving forward pixel by pixel using a for loop, until the ray hits something that the code wants it to show.

### Drawing Walls and Floors
In my code, 1s and 2s are different-colored walls, 3s and 4s are other floor colors. If the ray hits a section of the map marked, say, 1, it checks how far it has went (how many times the for loop has repeated) and draws a vertical line relative to the distance it went, to simulate depth effectively - the farther it went, the shorter the line.

The shading of the walls also depends on how far the ray went - the farther away, the darker it is, acting as another way to simulate depth.

### Sprite Drawing
Sprite drawing works in a similar fashion to wall drawing, but it also tracks the angle you are currently at to the sprite and draws an appropriate sprite correspondent to the angle, so that you see a different image from the right of it than at the front. Sprite drawing is used for all my objects, and for simplicity in coding, all of them except the projectile use a car sprite (AI-generated to save time).

### Collision
Wall collision checks the distance between the player's coordinates and the wall coordinates. It checks if moving will collide you into a wall, as if it checked if you were currently colliding with a wall, you'd already be stuck in the wall, which isn't what you'd want.

## New Things
### Z-Movement
This is my first project with jumping and gravity in 3D! The angles of raycasting had to be adjusted accordingly, to match your new height when you jump.

### Multi-Angled Sprites
As I mentioned before, the sprites have multiple angles to make them look more realistic, depending on which angle you look at it from.

### Object Jobs
To see what I could do, one object has the job of following you, one has the job of being you (so that you can see where you are, only in non-first person view), one just jumps up and down, and one zooms around the map in accordance with checkpoints it is instructed to go towards.

### Half-Walls/Boxes
Boxes! These are amazing, I managed to project them on the screen while still projecting the regular walls behind, without anything being cut off - AND you can jump on the boxes! It's really cool, definitely try it!

### Camera Angles
As I mentioned, you press 1, 2, or 3 to change to 3 different camera angles. They are 1st-person, behind, and in front camera angles. It's pretty cool, try them out!

## Closing Notes
This was made with pygame, and is my 3rd 3D project, and my 8th pygame game ever. I hope you enjoy viewing my creations!

The projectile is still a work in progress.

To run it, go to the demo link: [https://github.com/moosespy/3D_Explorer/releases/tag/v1.0.0], and run the executable.

No extra extensions or modules other than pygame, sys, math, and random were used in the creation of this project.
