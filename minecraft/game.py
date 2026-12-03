from direct.showbase.ShowBase import ShowBase
from mapmanager import mapmanager
from Hero import Hero

class Game(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)
        self.land = mapmanager()
        base.camLens.setFov(90)
        x,y = self.land.loadLand("land.txt")
        self.hero = Hero((x//2,y//2,2), self.land)

game = Game()
game.run()