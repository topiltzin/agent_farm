import calc

def test_multiply():
    assert calc.multiply(2, 3) == 6
    assert calc.multiply(-1, -1) == 1
    assert calc.multiply(-1, 1) == -1
