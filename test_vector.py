import pytest
from  vector import *

#test vector functions
def test_vector_distance1():
    first = Vector(2,2)
    second = Vector(3,3)
    assert vectorDistance(first, second) == 1

def test_vector_distance2():
    first = Vector(2,2)
    second = Vector(5,5)
    assert vectorDistance(first, second) != 1

def test_vector_distance3():
    first = Vector(2,2)
    second = Vector(4,4)
    assert vectorDistance(first, second) == 2

def test_vector_distance4():
    first = Vector(2,2)
    second = Vector(2,2)
    assert vectorDistance(first, second) == 0

def test_vector_distance5():
    first = Vector(2,2)
    second = Vector(2,5)
    assert vectorDistance(first, second) == 3

def test_makeUnitVector1():
    assert makeUnitVector(Vector(2,2), Vector(3,3)) == Vector(1,1)

def test_makeUnitVector2():
    a = makeUnitVector(Vector(2,2), Vector(2,5))
    assert makeUnitVector(Vector(2,2), Vector(2,5)) == Vector(0,1)

def test_makeUnitVector3():
    assert makeUnitVector(Vector(2,2), Vector(2,2)) == Vector(0,0)

def test_makeUnitVector4():
    assert makeUnitVector(Vector(2,2), Vector(4,4)) == Vector(1,1)

def test_makeUnitVector5():
    assert makeUnitVector(Vector(2,2), Vector(3,3)) != Vector(0,0)

def test_makeUnitVector6():
    a = makeUnitVector(Vector(5,4), Vector(2,3))
    assert makeUnitVector(Vector(5,4), Vector(2,3)) == Vector(-1,-0.3333333333333333)

def test_makeUnitVector7():
    a = makeUnitVector(Vector(5,4), Vector(3,2))
    assert makeUnitVector(Vector(5,4), Vector(3,2)) == Vector(-1,-1)

#test vector class
class TestVectorClass:
    def test_vector_class1():
        try:
            vector = Vector(1,1)
        except NameError:
            pytest.fail("Vector class does not exist")

    def test_vector_class2():
        vector1 = Vector(1,1)
        vector2 = Vector(1,1)
        assert vector1 + vector2 == Vector(2,2)

    def test_vector_class3():
        vector1 = Vector(2,2)
        vector2 = Vector(1,1)
        assert vector1 - vector2 == Vector(1,1)

    def test_vector_class4():
        vector1 = Vector(1,1)
        vector2 = Vector(1,1)
        assert vector1 == vector2

    def test_vector_class5():
        vector1 = Vector(1,1)
        vector2 = Vector(2,2)
        assert vector1 - vector2 == Vector(-1,-1)