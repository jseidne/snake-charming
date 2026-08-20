"""
Physics utility functions covering temperature conversion, force, energy, and work calculations.
 
Originally built as a Codecademy exercise; cleaned up with doc strings, type hints, a bug fix in f_to_c, and an if __name__ == "__main__" guard so it can be imported and tested without running the demo prints.
"""
 
 
def f_to_c(f_temp: float) -> float:
    """Convert a temperature from Fahrenheit to Celsius.
 
    Note: the original version of this function used (f_temp * 32) * (5/9), which is incorrect. The correct formula subtracts 32 before scaling.
    """
    c_temp = (f_temp - 32) * (5 / 9)
    return c_temp
 
 
def c_to_f(c_temp: float) -> float:
    """Convert a temperature from Celsius to Fahrenheit."""
    f_temp = (c_temp * (9 / 5)) + 32
    return f_temp
 
 
def get_force(mass: float, acceleration: float) -> float:
    """Calculate force (Newtons) using Newton's second law: F = ma."""
    return mass * acceleration
 
 
def get_energy(mass: float, c: float = 3 * (10 ** 8)) -> float:
    """Calculate energy (Joules) using mass-energy equivalence: E = mc^2.
 
    `c` defaults to the speed of light in meters/second.
    """
    return mass * c
 
 
def get_work(mass: float, acceleration: float, distance: float) -> float:
    """Calculate work (Joules) done by a force over a distance: W = Fd."""
    work = get_force(mass, acceleration)
    return work * distance
 
 
if __name__ == "__main__":
    # Demo values
    train_mass = 22680
    train_acceleration = 10
    train_distance = 100
    bomb_mass = 1
 
    f100_in_celsius = f_to_c(100)
    c0_in_fahrenheit = c_to_f(0)
 
    train_force = get_force(train_mass, train_acceleration)
    print(f'The GE train supplies {train_force} Newtons of force.')
 
    bomb_energy = get_energy(bomb_mass)
    print(f'A 1kg bomb supplies {bomb_energy} Joules.')
 
    train_work = get_work(train_mass, train_acceleration, train_distance)
    print(f'The GE train does {train_work} Joules of work over {train_distance} meters.')