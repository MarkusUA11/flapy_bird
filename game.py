from pygame import event, key, display, time, QUIT
from player import *

class Game:
    WIDTH = 800
    HEIGHT = 600
    FPS = 60

    def __init__(self):
        self.window = display.set_mode((self.WIDTH,self.HEIGHT))
        self.clock = time.Clock()
        display.set_caption("Flappy Bird")

        self.running = True
        self.lose = False

        self.player = Player(50,50,50,50)


    def run(self): 
        while self.running:
            for e in event.get():
               if e.type ==  QUIT:
                    running = False

               self.player_move()


               self.window.fill("skyblue")
               display.flip()
               self.clock.tick(self.FPS)