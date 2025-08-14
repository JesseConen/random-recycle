import pgzrun
import random

# --- Config ---
WIDTH = 800
HEIGHT = 600
CENTRE_X = WIDTH / 2
CENTRE_Y = HEIGHT / 2
CENTRE = (CENTRE_X, CENTRE_Y)
FONT_COLOR = (255, 255, 255)

FINAL_LEVEL = 6
START_SPEED = 10  # higher = slower; speed increases as level goes up

# The item you must click each level (rotates)
TARGETS = ["paper", "battery", "bottle", "plastic", "chips", "paper"]

# Distractors pool (keep theme: recycle/trash items)
DISTRACTORS = ["battery", "bottle", "chips", "plastic"]

# --- State ---
game_over = False
game_complete = False
current_level = 1
items = []
animations = []

def draw():
    screen.clear()
    screen.blit("bg", (0, 0))

    if game_over:
        display_message("GAME OVER", "Click to restart")
    elif game_complete:
        display_message("YOU RECYCLED IT ALL!", "Click to play again")
    else:
        # Level banner/instructions
        screen.draw.text(f"Level {current_level}: Find {current_target().upper()}",
                         midtop=(CENTRE_X, 10), fontsize=36, color="white")
        for item in items:
            item.draw()

def update():
    global items
    if not game_over and not game_complete and len(items) == 0:
        items = make_items(current_level)

def on_mouse_down(pos):
    global items, current_level, game_over, game_complete
    if game_over or game_complete:
        reset_game()
        return

    for item in items:
        if item.collidepoint(pos):
            # Images use "<name>img", so compare against that
            if item.image == current_target() + "img":
                handle_game_complete()
            else:
                handle_game_over()
            break

# --- Helpers ---

def current_target():
    idx = min(current_level, len(TARGETS)) - 1
    return TARGETS[idx]

def make_items(number_of_extra_items):
    # 1 target + N distractors
    to_create = [current_target()]
    pool = [d for d in DISTRACTORS if d != current_target()]
    for _ in range(number_of_extra_items):
        to_create.append(random.choice(pool))

    new_items = create_items(to_create)
    layout_items(new_items)
    animate_items(new_items)
    return new_items

def create_items(names):
    # Your assets are named e.g. "paperimg", "bottleimg", etc.
    new_items = []
    for name in names:
        item = Actor(name + "img")
        new_items.append(item)
    return new_items

def layout_items(items_to_layout):
    number_of_gaps = len(items_to_layout) + 1
    gap_size = WIDTH / number_of_gaps
    random.shuffle(items_to_layout)
    for index, item in enumerate(items_to_layout):
        item.x = (index + 1) * gap_size
        item.y = random.randint(60, 140)  # start near top with some variation

def animate_items(items_to_animate):
    global animations
    animations.clear()
    for item in items_to_animate:
        duration = max(1.0, START_SPEED - (current_level - 1))  # never <= 0
        item.anchor = ("center", "bottom")
        anim = animate(item, duration=duration, on_finished=handle_game_over, y=HEIGHT)
        animations.append(anim)

def handle_game_over():
    global game_over
    if not game_complete:
        game_over = True
        stop_animations(animations)

def handle_game_complete():
    global current_level, items, animations, game_complete
    stop_animations(animations)
    if current_level >= FINAL_LEVEL:
        game_complete = True
    else:
        current_level += 1
        items = []
        animations = []

def stop_animations(anims):
    for a in anims:
        if a.running:
            a.stop()

def display_message(heading_text, sub_heading_text):
    screen.draw.text(heading_text, fontsize=60, center=CENTRE, color=FONT_COLOR)
    screen.draw.text(sub_heading_text, fontsize=32,
                     center=(CENTRE_X, CENTRE_Y + 40), color=FONT_COLOR)

def reset_game():
    global game_over, game_complete, current_level, items, animations
    game_over = False
    game_complete = False
    current_level = 1
    items = []
    animations = []

pgzrun.go()
