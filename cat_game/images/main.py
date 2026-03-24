import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 1000, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sincaui")

clock = pygame.time.Clock()

cursor_img = pygame.image.load("images/cursor.png").convert_alpha()
cursor_img = pygame.transform.scale(cursor_img,(70,70))
pygame.mouse.set_visible(False)

background_intro = pygame.image.load("images/background_choose1.jpeg").convert()
background_intro = pygame.transform.scale(background_intro,(WIDTH,HEIGHT))

background_cat = pygame.image.load("images/background_cat2.jpg").convert()
background_cat = pygame.transform.scale(background_cat,(WIDTH,HEIGHT))

title_font = pygame.font.Font("fonts/Silkscreen-Bold.ttf",120)
screen_title_font = pygame.font.Font("fonts/Silkscreen-Bold.ttf",60)
small_font = pygame.font.SysFont(None,22)
prompt_font = pygame.font.Font("fonts/Silkscreen-Bold.ttf",28)

title_text = title_font.render("SINCAUI",True,(0,0,128))
title_x = WIDTH//2 - title_text.get_width()//2
title_y = 20

prompt_text = prompt_font.render("Press any key to start",True,(0,0,128))
prompt_x = WIDTH//2 - prompt_text.get_width()//2
prompt_y = title_y + title_text.get_height() + 10

car_img = pygame.image.load("images/car_choose1.png").convert_alpha()
car_img = pygame.transform.scale2x(car_img)
car_img = pygame.transform.scale2x(car_img)
car_img = pygame.transform.flip(car_img,True,False)

car_x = -car_img.get_width()
car_y = HEIGHT - car_img.get_height()
car_speed = 200


def intro_screen():
    

    global car_x
    waiting = True

    while waiting:

        dt = clock.tick(60)/1000

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                waiting = False

        car_x += car_speed * dt

        if car_x > WIDTH:
            car_x = -car_img.get_width()

        screen.blit(background_intro,(0,0))
        screen.blit(title_text,(title_x,title_y))
        screen.blit(car_img,(car_x,car_y))

        pygame.draw.rect(
            screen,(255,255,255),
            (prompt_x-10,prompt_y-10,
            prompt_text.get_width()+20,
            prompt_text.get_height()+20),3)

        screen.blit(prompt_text,(prompt_x,prompt_y))

        mouse = pygame.mouse.get_pos()
        screen.blit(cursor_img,mouse)

        pygame.display.flip()
def choose_cat_screen():

    choose_title = screen_title_font.render("Choose Your Cat",True,(0,0,128))
    choose_x = WIDTH//2 - choose_title.get_width()//2
    choose_y = 10

    cats = {

    "gray":[pygame.image.load(f"images/graycat_choose{i}.png").convert_alpha()for i in range(1,6)],
    "yellow":[pygame.image.load(f"images/yellowcat_choose{i}.png").convert_alpha()for i in range(1,5)],
    "black":[pygame.image.load(f"images/blackcat_choose{i}.png").convert_alpha()for i in range(1,5)],
    "white":[pygame.image.load(f"images/whitecat_choose{i}.png").convert_alpha()for i in range(1,5)],
    "mixed":[pygame.image.load(f"images/mixedcat_choose{i}.png").convert_alpha()for i in range(1,4)],
    "orange":[pygame.image.load(f"images/orangecat_choose{i}.png").convert_alpha()for i in range(1,5)]

    }

    cat_names = list(cats.keys())

    CAT_SIZE = (230,230)

    for key in cats:
        cats[key] = [pygame.transform.scale(frame,CAT_SIZE) for frame in cats[key]]

    cat_index = {key:0 for key in cats}
    cat_timer = {key:0 for key in cats}

    animation_speed = 0.11

    cat_positions = [

    (40,260),
    (200,260),
    (380,260),
    (540,260),
    (720,260),
    (870,260)

    ]

    box_positions = [

    (90,380),
    (240,110),
    (420,380),
    (590,110),
    (760,380),
    (890,110)

    ]

    traits = {

    "gray":["Betsy","-","Intelligent","Curious","Calm"],
    "yellow":["Maya","-","Social","Friendly","Affectionate"],
    "black":["Ms.Cobb","-","Loyal","Playful","Quiet"],
    "white":["Jessica","-","Sweet","Caring","Reserved"],
    "mixed":["Sanjana","-","Sassy","Athletic","Bold"],
    "orange":["Madison","-","Daring","Foodie","Goofy"]

    }

    BOX_WIDTH = 180
    BOX_HEIGHT = 110

    running = True
    selected_cat = None

    while running:

        clock.tick(60)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:

                mouse = pygame.mouse.get_pos()

                for i,key in enumerate(cat_names):

                    x,y = cat_positions[i]
                    rect = pygame.Rect(x-60,y-60,120,120)

                    if rect.collidepoint(mouse):

                        selected_cat = key
                        running = False

        for key in cats:

            cat_timer[key] += animation_speed

            if cat_timer[key] >= 1:
                cat_timer[key] = 0
                cat_index[key] = (cat_index[key]+1) % len(cats[key])

        screen.blit(background_cat,(0,0))
        screen.blit(choose_title,(choose_x,choose_y))

        for i,key in enumerate(cat_names):

            x,y = cat_positions[i]
            frame = cats[key][cat_index[key]]

            screen.blit(frame,(x-60,y-60))

        for i,key in enumerate(cat_names):

            box_x,box_y = box_positions[i]

            rect = pygame.Rect(box_x-BOX_WIDTH//2,box_y,BOX_WIDTH,BOX_HEIGHT)
            pygame.draw.rect(screen,(255,255,255),rect,3)

            trait_list = traits[key]

            for j,trait in enumerate(trait_list):

                text = small_font.render(trait,True,(0,0,128))
                screen.blit(text,(box_x-text.get_width()//2,box_y+5+j*18))

        mouse = pygame.mouse.get_pos()
        screen.blit(cursor_img,mouse)

        pygame.display.flip()

    return selected_cat

def chosen_cat_screen(cat):

    cat_names = {
    "gray":"whiskers",
    "yellow":"pudding",
    "black":"leo",
    "white":"luna",
    "mixed":"mimi",
    "orange":"honey"
    }

    cat_name = cat_names[cat]

    current_accessory = 1

    cat_image = pygame.image.load(f"images/{cat_name}{current_accessory}.png").convert_alpha()
    cat_image = pygame.transform.scale(cat_image,(600,600))

    cat_x = 20
    cat_y = 10

    accessory_images = [

    pygame.image.load("images/accessory1.png").convert_alpha(),
    pygame.image.load("images/accessory2.png").convert_alpha(),
    pygame.image.load("images/accessory3.png").convert_alpha(),
    pygame.image.load("images/accessory4.png").convert_alpha(),
    pygame.image.load("images/accessory5.png").convert_alpha()

    ]

    accessory_images = [pygame.transform.scale(img,(200,200)) for img in accessory_images]

    accessory_boxes = [
    (685,210),
    (860,140),
    (860,260),
    (685,350),
    (860,380)
    ]

    BOX_W = 130
    BOX_H = 110

    next_button = pygame.Rect(840,530,130,50)

    title = screen_title_font.render("Equip Your Cat!!",True,(0,0,128))
    title_x = WIDTH//2 - title.get_width()//2
    title_y = 4

    running = True

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:

                mouse = pygame.mouse.get_pos()

                for i,(x,y) in enumerate(accessory_boxes):

                    rect = pygame.Rect(x,y,BOX_W,BOX_H)

                    if rect.collidepoint(mouse):

                        current_accessory = i+1

                        cat_image = pygame.image.load(
                        f"images/{cat_name}{current_accessory}.png"
                        ).convert_alpha()

                        cat_image = pygame.transform.scale(cat_image,(600,600))

                if next_button.collidepoint(mouse):
                    running = False

        screen.blit(background_cat,(0,0))
        screen.blit(title,(title_x,title_y))
        screen.blit(cat_image,(cat_x,cat_y))

        for i,(x,y) in enumerate(accessory_boxes):

            rect = pygame.Rect(x,y,BOX_W,BOX_H)
            pygame.draw.rect(screen,(255,255,255),rect,3)

            icon = accessory_images[i]

            screen.blit(icon,
            (x + BOX_W//2 - icon.get_width()//2,
             y + BOX_H//2 - icon.get_height()//2))

        pygame.draw.rect(screen,(255,255,255),next_button,3)

        next_text = small_font.render("Next",True,(0,0,128))
        screen.blit(next_text,(next_button.x+40,next_button.y+15))

        mouse = pygame.mouse.get_pos()
        screen.blit(cursor_img,mouse)

        pygame.display.flip()

    return f"{cat_name}{current_accessory}"


def fight_screen(player_cat):

    CAT_X = 120
    CAT_Y = 215

    SPIDER_X = 650
    SPIDER_Y = 270

    PLAYER_BAR_X = 120
    PLAYER_BAR_Y = 140

    SPIDER_BAR_X = 640
    SPIDER_BAR_Y = 140

    BUTTON_Y = 500
    ATTACK25_X = 60
    ATTACK50_X = 100
    ATTACK75_X = 160

    BAR_SIZE = (400,300)
    BUTTON_SIZE = (160,200)
   
    player_cat = pygame.image.load(f"images/{player_cat}.png").convert_alpha()
    player_cat = pygame.transform.scale(player_cat,(320,320))

    fight_bg = pygame.image.load("images/fight_background.jpg").convert()
    fight_bg = pygame.transform.scale(fight_bg,(WIDTH,HEIGHT))

    spiderman = pygame.image.load("images/spiderman_idle.png").convert_alpha()
    spiderman = pygame.transform.scale(spiderman,(350,350))

    player_full = pygame.transform.scale(pygame.image.load("images/player_full.png").convert_alpha(),BAR_SIZE)
    player_75 = pygame.transform.scale(pygame.image.load("images/player_75.png").convert_alpha(),BAR_SIZE)
    player_25 = pygame.transform.scale(pygame.image.load("images/player_25.png").convert_alpha(),BAR_SIZE)
    player_0 = pygame.transform.scale(pygame.image.load("images/player_0.png").convert_alpha(),BAR_SIZE)

    spider_full = pygame.transform.scale(pygame.image.load("images/spiderman_full.png").convert_alpha(),BAR_SIZE)
    spider_75 = pygame.transform.scale(pygame.image.load("images/spiderman_75.png").convert_alpha(),BAR_SIZE)
    spider_50 = pygame.transform.scale(pygame.image.load("images/spiderman_50.png").convert_alpha(),BAR_SIZE)
    spider_25 = pygame.transform.scale(pygame.image.load("images/spiderman_25.png").convert_alpha(),BAR_SIZE)
    spider_0 = pygame.transform.scale(pygame.image.load("images/spiderman_0.png").convert_alpha(),BAR_SIZE)

    attack25 = pygame.transform.scale(pygame.image.load("images/attack_button25.png").convert_alpha(),BUTTON_SIZE)
    attack50 = pygame.transform.scale(pygame.image.load("images/attack_button50.png").convert_alpha(),BUTTON_SIZE)
    attack75 = pygame.transform.scale(pygame.image.load("images/attack_button75.png").convert_alpha(),BUTTON_SIZE)

    player_health = 100
    spiderman_health = 100

    attack25_rect = pygame.Rect(ATTACK25_X,BUTTON_Y,BUTTON_SIZE[0],BUTTON_SIZE[1])
    attack50_rect = pygame.Rect(ATTACK50_X,BUTTON_Y,BUTTON_SIZE[0],BUTTON_SIZE[1])
    attack75_rect = pygame.Rect(ATTACK75_X,BUTTON_Y,BUTTON_SIZE[0],BUTTON_SIZE[1])

    running = True

    while running:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:

                mouse = pygame.mouse.get_pos()

                if attack25_rect.collidepoint(mouse):
                    spiderman_health -= 25

                if attack50_rect.collidepoint(mouse):
                    spiderman_health -= 50

                if attack75_rect.collidepoint(mouse):
                    spiderman_health -= 75

                if spiderman_health < 0:
                    spiderman_health = 0

        screen.blit(fight_bg,(0,0))

        screen.blit(player_cat,(CAT_X,CAT_Y))
        screen.blit(spiderman,(SPIDER_X,SPIDER_Y))

        if player_health == 100:
            screen.blit(player_full,(PLAYER_BAR_X,PLAYER_BAR_Y))
        elif player_health == 75:
            screen.blit(player_75,(PLAYER_BAR_X,PLAYER_BAR_Y))
        elif player_health == 25:
            screen.blit(player_25,(PLAYER_BAR_X,PLAYER_BAR_Y))
        else:
            screen.blit(player_0,(PLAYER_BAR_X,PLAYER_BAR_Y))

        if spiderman_health >= 100:
            screen.blit(spider_full,(SPIDER_BAR_X,SPIDER_BAR_Y))
        elif spiderman_health >= 75:
            screen.blit(spider_75,(SPIDER_BAR_X,SPIDER_BAR_Y))
        elif spiderman_health >= 50:
            screen.blit(spider_50,(SPIDER_BAR_X,SPIDER_BAR_Y))
        elif spiderman_health >= 25:
            screen.blit(spider_25,(SPIDER_BAR_X,SPIDER_BAR_Y))
        else:
            screen.blit(spider_0,(SPIDER_BAR_X,SPIDER_BAR_Y))

        screen.blit(attack25,(ATTACK25_X,BUTTON_Y))
        screen.blit(attack50,(ATTACK50_X,BUTTON_Y))
        screen.blit(attack75,(ATTACK75_X,BUTTON_Y))

        mouse = pygame.mouse.get_pos()
        screen.blit(cursor_img,mouse)

        pygame.display.flip()
        clock.tick(60)


intro_screen()
chosen = choose_cat_screen()
final_cat = chosen_cat_screen(chosen)
fight_screen(final_cat)

pygame.quit()
sys.exit()