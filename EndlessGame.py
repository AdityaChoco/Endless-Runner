import pgzrun, pyautogui, random
WIDTH, HEIGHT=pyautogui.size()
TITLE="EndlessGame"

player=Actor('fishy.png')
player.pos=(WIDTH/2,HEIGHT-100)
enemies=[]
game_state="Start"
def create_enemies():
    enemy=Actor('jerry.png')
    enemy.pos=(random.randint(0,WIDTH-10),0)
    enemies.append(enemy)



def draw():
    screen.clear()
    player.draw()
    if game_state=="Start":
        screen.draw.text("Press space to start the game\n Use left and right arrow keys to move\n Collect all the coins\n Do NOT touch the enemies",center=(WIDTH/2,HEIGHT/2))
    elif game_state=="Play":
        for i in enemies:
            i.draw()


def update():
    global game_state
    if keyboard.space and game_state=="Start":
        game_state="Play"
    if keyboard.left and player.x>10:
        player.x-=10
    if keyboard.right and player.x<WIDTH-10:
        player.x+=10

    for i in enemies:
        i.y+=10

    if random.randint(0,100)<2:
        create_enemies()

pgzrun.go()