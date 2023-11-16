#test vector functions
def test_vector_distance1():
    first = Vector(2,2)
    second = Vector(3,3)
    assert vectorDistance(first, second) == 1

def test_vector_distance2():
    first = Vector(2,2)
    second = Vector(5,6)
    assert vectorDistance(first, second) != 1

def test_vector_distance3():
    first = Vector(2,2)
    second = Vector(4,4)
    assert vectorDistance(first, second) == 2

def test_vector_distance4():
    assert False

def test_vector_distance5():
    assert False

def test_makeUnitVector1():
    assert False

def test_makeUnitVector2():
    assert False

def test_makeUnitVector3():
    assert False

def test_makeUnitVector4():
    assert False

def test_makeUnitVector5():
    assert False