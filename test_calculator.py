from calculator import add, subtract

def test_add():
    assert add(5, 3) == 8

def test_add_negative():
    assert add(-2, -3) == -5

def test_add_zero():
    assert add(5, 0) == 5

def test_add_two_positive():
 feature/addition
    assert add(10, 20) == 30

    assert add(10, 20) == 30

def test_subtract():
    assert subtract(8, 3) == 5

def test_subtract_negative():
    assert subtract(-2, -3) == 1

def test_subtract_zero():
    assert subtract(5, 0) == 5
 main
