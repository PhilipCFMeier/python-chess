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

def makeUnitVector(x1: int, y1: int, x2: int, y2: int) -> Vector:
    '''returns the unit vector of the vector defined by the two points'''
    distance = vectorDistance(x1, y1, x2, y2)
    return (int((x2 - x1) / distance), int((y2 - y1) / distance))

def addVector(x1: int, y1: int, x2: int, y2: int) -> Vector:
    '''returns the sum of two vectors'''
    return (x1 + x2, y1 + y2)

def vectorDistance(x1: int, y1: int, x2: int, y2: int) -> int:
    '''returns the distance between two 2d vectors'''
    return int(abs(math.sqrt((x1 - x2)**2 + (y1 - y2)**2)))