import pgzrun,random
WIDTH,HEIGHT=500,500
TITLE="Shooting game"
creeper=Actor("creeper2.png")
creeper.pos=random.randint(50,450),random.randint(50,450)
score=0
message="shoot the creeper :)"
def draw():
    screen.clear()
    creeper.draw()
    screen.draw.text(message,(20,20),color=" purple")
    screen.draw.text("score:"+str(score),(50,50),color=" yellow")
def on_mouse_down(pos):
    global score,message
    print (pos)
    if creeper.collidepoint(pos):
        score+=10
        message="score + 10!"
    else:
        score-=5
        message="HA. you missed it. lol"
    creeper.pos=random.randint(50,450),random.randint(50,450)





pgzrun.go()
