import pgzrun
from random import randint, choice,shuffle

WIDTH = 800
HEIGHT = 600
TITLE = "Sustainable paperbags"
CENTER_X = WIDTH / 2
CENTER_Y = HEIGHT/ 2
CENTER = (CENTER_X,CENTER_Y)
FINAL_LEVEL = 6
START_SPEED = 10
ITEMS = ["bag","battery","bottle","chips"]

game_over = False
game_complete = False
current_level = 1
items = []
animations = []

def draw():
    global game_complete, game_over, items
    screen.clear()
    screen.blit("bg",(0,0))
    if game_over:
        display_msg("GAME OVER", "YOU LOST")
    elif game_complete:
        display_msg("GAME COMPLETE","YOU WON!")
    else:
        for item in items:
            item.draw()    




def update():
    global items 
    if len(items) == 0:
        items = make_items(current_level)

def make_items(extra_items):
    items_to_create = get_option(extra_items)
    new_items = create_items(items_to_create)
    layout_items(new_items)
    animate_items(new_items)
    return new_items

def get_option(extra_items):
    items_to_create = ["paper"]
    for i in range(extra_items):
        random_option = choice(ITEMS)
        items_to_create.append(random_option)
    return items_to_create

def create_items(items_to_create):
    new_items = []
    for i in items_to_create:
        item = Actor(i+"img")
        new_items.append(item)
    return new_items

def layout_items(new_items):
    number_of_gaps = len(new_items) + 1
    gap_size = WIDTH/number_of_gaps
    shuffle(new_items)
    for index,item in enumerate(new_items):
        new_x_pos = (index + 1)*gap_size
        item.x = new_x_pos

def animate_items(items_to_animate):
    global animations
    for item in items_to_animate:
        duration = START_SPEED - current_level
        item.anchor = ("center","bottom")
        animation = animate(item,duration = duration,on_finished = handle_game_over,y=HEIGHT)
        animations.append(animation)

def handle_game_over():
    global game_over
    game_over = True

def on_mouse_down(pos):
    global items
    for item in items:
        if item.collidepoint(pos):
            if "paper" in item.image:
                handle_game_complete()
            else:
                handle_game_over() 

def handle_game_complete():
    global items, game_complete, current_level, animations
    stop_animations(animations)
    if current_level == FINAL_LEVEL:
        game_complete = True
    else:
        current_level += 1 
        items = []
        animations = []

def stop_animations(animations_to_stop):
    for animation in animations_to_stop:
        if animation.running:
            animation.stop()

def display_msg(main_text,sub_text):
    screen.draw.text(main_text,fontsize = 60,center = CENTER,color = "navy")
    screen.draw.text(sub_text,fontsize = 30, center = (CENTER_X,CENTER_Y+30),color = "navy")




pgzrun.go()