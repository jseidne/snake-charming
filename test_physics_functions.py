"""
Tests for physics_functions.py
 
Run with: pytest test_physics_functions.py
"""


from physics_functions import f_to_c, c_to_f, get_force, get_energy, get_work

def test_f_to_c():
    assert round(f_to_c(100), 2) == 37.78
    assert round(f_to_c(32), 2) == 0.0

def test_c_to_f():
    assert round(c_to_f(0), 2) == 32.0
    assert round(c_to_f(100), 2) == 212.0

def test_get_force():
    assert get_force(10, 5) == 50

def test_get_energy():
    # E = mc^2, with c defaulting to speed of light
    assert get_energy(1) == 3 * (10**8)

def test_get_work():
    assert get_work(10, 5, 2) == 100  # force(50) * distance(2)
