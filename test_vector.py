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
    assert makeUnitVector(Vector(2,2), Vector(2,5)) == Vector(0,3)

def test_makeUnitVector3():
    assert makeUnitVector(Vector(2,2), Vector(2,2)) == Vector(0,0)

def test_makeUnitVector4():
    assert makeUnitVector(Vector(2,2), Vector(4,4)) == Vector(2,2)

def test_makeUnitVector5():
    assert makeUnitVector(Vector(2,2), Vector(3,3)) != Vector(0,0)

#test vector class
def test_vector_class1():
    try:
        vector = Vector(1,1)
    except NameError:
        pytest.fail("Vector class does not exist")

def test_vector_class2():
    assert False

def test_vector_class3():
    assert False

def test_vector_class4():
    assert False

def test_vector_class5():
    assert False