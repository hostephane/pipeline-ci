from lib import average


def test_verage():
    assert average([10, 20, 30]) == 20
    assert average([11, -11, 10, 20]) == 7.5
    assert average([]) == 0