from code.Const import WIN_WIDTH, ENTITY_SPEED
from code.Entity import Entity


class Background(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.pos_x = float(position[0])
        self.speed = ENTITY_SPEED[name]


    def move(self):
        self.pos_x -= self.speed

        if self.pos_x <= -WIN_WIDTH:
            self.pos_x += 2 * WIN_WIDTH

        self.rect.left = int(self.pos_x)