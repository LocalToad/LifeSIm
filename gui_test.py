from itertools import count
from operator import length_hint

import pygame
import pygame as py
from pygame.examples.aliens import main_dir
def game(actions, best_set=None):
    py.init()

    screen_width = 800
    screen_height = 600

    Screen = py.display.set_mode((screen_width, screen_height))

    gravity = .005

    player = py.Rect(100, 510, 30, 40)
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

    list = (1,1,1,1,1,1,1,1,1,1)





    action_index = 0
    turn_count = 0

    set_index = 0
    run = True
    while run:
        if best_set is None:
            if action_index >= len(actions):
                return player.y
        if best_set is not None:
            if action_index == len(actions) and set_index == len(best_set):
                return player.y
            elif action_index == len(actions) and set_index is not len(best_set):
                s += 1
        Screen.fill((0, 0, 0))

        for floor in floor_rects:
            py.draw.rect(Screen, floor_colour, floor)
        py.draw.rect(Screen, (0, 255, 255), player)
        py.draw.rect(Screen, (0, 255, 0), goal)
        #elif key[py.K_s] == True:
            #player.move_ip(0, 1)
        if player.colliderect(goal):
            return "Win"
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




        #key = py.key.get_pressed()
        if best_set == None:
            key = actions[action_index]
        elif len(best_set) is not None:
            best_set_len = len(best_set)
            s = 0
            if s is not best_set_len:
                key = best_set[s][action_index]
                s += 1
            elif s is best_set_len:
                action_index = 0
                key = actions[action_index]
                s += 1
            else:
                key = actions[action_index]
        if key == 0:
            player.move_ip(-1, 0)
        elif key == 1:
            player.move_ip(1, 0)
        elif key == 2 and is_on_ground:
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

        if turn_count == 49:
            turn_count = 0
            action_index += 1
        else:
            turn_count += 1



        py.display.update()
    pygame.quit()
    return None