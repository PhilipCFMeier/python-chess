class Vector:
    x : int
    y : int
    def __init__(self, x_ : int, y_ : int):
        self.x = x_
        self.y = y_

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        if self.x == other.x and self.y == other.y:
            return True
        return False