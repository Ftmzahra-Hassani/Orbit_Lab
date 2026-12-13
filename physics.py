
import numpy as np

from planets import G, SUN_MASS


def gravitational_acceleration(position):
    """
    Calculate the gravitational acceleration
    caused by the Sun on a planet.

    Parameters:
        position: Planet position [x, y] in meters

    Returns:
        Acceleration vector [ax, ay] in m/s^2
    """

    distance = np.linalg.norm(position)

    if distance == 0:
        raise ValueError("Planet cannot be at the Sun's center!")

    acceleration = -G * SUN_MASS * position / distance**3

    return acceleration

from planets import AU

# Earth's initial position
earth_position = np.array([AU, 0])

# Calculate gravitational acceleration
earth_acceleration = gravitational_acceleration(earth_position)

print("Earth's gravitational acceleration:")
print(earth_acceleration)

print("Acceleration magnitude:")
print(np.linalg.norm(earth_acceleration))


def orbital_velocity(distance):
    """
    Calculate circular orbital speed.

    Parameters:
        distance: Distance from the Sun in meters

    Returns:
        Orbital speed in meters per second
    """

    speed = np.sqrt(G * SUN_MASS / distance)

    return speed


def velocity_verlet_step(position, velocity, dt):
    """
    Update planet position and velocity
    using the Velocity Verlet method.
    """

    acceleration = gravitational_acceleration(position)

    new_position = (
        position
        + velocity * dt
        + 0.5 * acceleration * dt**2
    )

    new_acceleration = gravitational_acceleration(new_position)

    new_velocity = (
        velocity
        + 0.5 * (acceleration + new_acceleration) * dt
    )

    return new_position, new_velocity

def orbital_period(distance):
    period = 2 * np.pi * np.sqrt(
        distance**3 / (G * SUN_MASS)
    )

    return period

