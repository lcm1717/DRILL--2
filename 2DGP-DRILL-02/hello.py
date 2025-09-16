from pico2d import *
import math

open_canvas()
grass = load_image('grass.png')
character = load_image('character.png')

while True:

    x, y = 400, 90


    while x < 750:
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x += 2
        delay(0.01)


    while y < 510:
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        y += 2
        delay(0.01)


    while x > 50:
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        x -= 2
        delay(0.01)


    while y > 90:
        clear_canvas_now()
        grass.draw_now(400, 30)
        character.draw_now(x, y)
        y -= 2
        delay(0.01)


    cx, cy = 400, 300
    r = 200
    angle = 0

    while angle < 2 * math.pi:
        clear_canvas_now()
        grass.draw_now(400, 30)
        x = cx + r * math.cos(angle)
        y = cy + r * math.sin(angle)
        character.draw_now(x, y)
        angle += 0.02
        delay(0.01)

close_canvas()
