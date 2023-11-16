#test vector functions
def test_vector_distance1():
    first = Vector(2,2)
    second = Vector(3,3)
    assert vectorDistance(first, second) == 1

def test_vector_distance2():
    first = Vector(2,2)
    second = Vector(5,6)
    assert vectorDistance(first, second) != 1