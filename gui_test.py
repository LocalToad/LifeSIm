
import pygame
import pygame as py

py.init()

screen_width = 800
screen_height = 600

Screen = py.display.set_mode((screen_width, screen_height))

gravity = .005

player_y = 510
player = py.Rect(300, player_y, 30, 40)
player_vel_y = 0
is_on_ground = False
player_speed = 0.5
jump = 1
index = 0

floor_rects = [
    py.Rect(100, 570, 700, 30),
    py.Rect(0, 470, 600, 30),
    py.Rect(200, 370, 500, 30),
    py.Rect(100, 270, 200, 30),
    py.Rect(500, 270, 200, 30),
    py.Rect(0, 170, 150, 30),
    py.Rect(300, 170, 200, 30),
    py.Rect(650, 170, 150, 30),
]
floor_colour = (255, 120, 0)

goal = py.Rect(390, 130, 20, 40)

run = True
while run:
    if player.colliderect(goal):
        run = False
    Screen.fill((0, 0, 0))

    for floor in floor_rects:
        py.draw.rect(Screen, floor_colour, floor)
    py.draw.rect(Screen, (0, 255, 255), player)
    py.draw.rect(Screen, (0, 255, 0), goal)
    #elif key[py.K_s] == True:
        #player.move_ip(0, 1)
    if not is_on_ground:
        for floor in floor_rects:
            test_rect = py.Rect(player.x, player.y + 1, player.width, player.height)
            if test_rect.colliderect(floor):
                is_on_ground = True
                index = floor_rects.index(floor)
                break
    elif is_on_ground:
        if player.x+player.width < floor_rects[index].x:
            is_on_ground = False
        elif player.x > floor_rects[index].x+floor_rects[index].width:
            is_on_ground = False
    if is_on_ground:
        player_vel_y = 0
    else:
        player_vel_y += gravity
        player.y += player_vel_y




    key = py.key.get_pressed()
    if key[py.K_a]:
        player.move_ip(-1, 0)
    elif key[py.K_d]:
        player.move_ip(1, 0)
    elif key[py.K_w] and is_on_ground:
        player_vel_y += -jump
        player.y += player_vel_y
        is_on_ground = False


    for event in py.event.get():
        if event.type == py.QUIT:
            run = False

    if player.x >= screen_width - player.width:
        player.x = screen_width - player.width
    elif player.x <= 0: player.x = 0

    for floor in floor_rects:
        test_rect = py.Rect(player.x, player.y - 1, player.width, player.height)
        if test_rect.colliderect(floor):
            player.y = floor.y + floor.height

    if player_vel_y > 1:
        player_vel_y = 1

    if not is_on_ground:
        player_vel_y += gravity
        player.y += player_vel_y

    if player.y > screen_height:
        run = False

    py.display.update()

pygame.quit()