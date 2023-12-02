class Vector:
    x : int
    y : int
    def __init__(self, x : int = 0, y : int = 0):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        if self.x == other.x and self.y == other.y:
            return True
        return False

    def __sub__ (self, other):
        return Vector(self.x - other.x, self.y - other.y)

def makeUnitVector(first:Vector, second: Vector) -> Vector:
    '''
    returns the unit vector of the vector defined by the two points
    returns a zero vector if the distance between the two points is zero
    
    vector components are NOT rounded or type casted to int to allow for downstream
    checking of move legality: in Chebyshev distance, the components of a vector 
    must always be integers
    '''
    distance = vectorDistance(first, second)
    
    if distance == 0:
        return Vector(0,0)
        
    return Vector( int(second.x - first.x)/distance, int(second.y - first.y)/distance)


def vectorDistance(first:Vector, second: Vector) -> int:
    '''
    This function calculates the distance between two vectors based on Chebyshev distance
    References:
    https://en.wikipedia.org/wiki/Chebyshev_distance
    https://chris3606.github.io/GoRogue/articles/grid_components/measuring-distance.html#getting-distance-between-locations
    https://www.chessprogramming.org/Distance#15x15
    No code was copied from these sources
    '''
    newX = second.x - first.x
    newY = second.y - first.y
    return max(abs(newX), abs(newY))