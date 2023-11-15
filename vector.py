import math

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

    def __add__ (self, other):
        return Vector(self.x + other.x, self.y + other.y)

def makeUnitVector(first:Vector, second: Vector) -> Vector:
    '''returns the unit vector of the vector defined by the two points'''
    distance = vectorDistance((first.x, first.y), (second.x, second.y))
    return (int((second.x - second.x) / distance), int((second.y -first.y) / distance))

def vectorDistance(first:Vector, second: Vector) -> int:
    '''returns the distance between two 2d vectors'''
    return int(abs(math.sqrt((first.x - second.x)**2 + (first.y - second.y)**2)))