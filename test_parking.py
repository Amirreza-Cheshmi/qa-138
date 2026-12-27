from parking_p import pariking_fee
# from parking import is_valid_code

def test_free_hours_138(free_hours):
    x = pariking_fee(1)
    assert free_hours(x) == 0

def test_4_hours_138(hours):
    assert hours(4) == 6

def test_freemin_hours_138(freemin_hours):
    assert freemin_hours(2.99) == 0

def test_freemax_hours_138(freemax_hours):
    assert freemax_hours(7.99) == 7.99

def test_freemax_hours_138(freemax_hours):
    assert freemax_hours(6.99) == 6.99

def test_freemax_hours_138(freemax_hours):
    assert freemax_hours(5.99) == 5.99

def test_special_138(hours):
    assert hours(0) == 3