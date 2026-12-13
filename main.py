
import numpy as np

from planets import AU, PLANETS
from physics import (
    orbital_velocity,
    velocity_verlet_step,
    orbital_period
)
from visualization import (
    animate_solar_system,
    plot_energy,
    plot_kepler_law
)
from diagnostics import (
    calculate_mechanical_energy,
    export_planet_data,
    print_planet_dashboard,
    explore_planet
)


# Simulation settings
dt = 6 * 60 * 60
simulation_years = 12

total_steps = int(
    simulation_years * 365.25 * 24 * 3600 / dt
)

# Store planetary trajectories and energies
trajectories = {}
energy_history = {}

print("ORBIT LAB - Solar System")
print("----------------------------")

# Initialize planets
for planet in PLANETS:

    name = planet["name"]
    distance = planet["distance"]

    position = np.array([distance, 0.0])

    speed = orbital_velocity(distance)

    velocity = np.array([0.0, speed])

    planet["position"] = position
    planet["velocity"] = velocity

    trajectories[name] = []
    energy_history[name] = []

    print(f"{name}: {speed / 1000:.2f} km/s")
    period = orbital_period(distance)

    period_days = period / (24 * 3600)

    period_years = period / (365.25 * 24 * 3600)

    print(f"  Orbital Period: {period_days:.2f} days")
    print(f"  Orbital Period: {period_years:.3f} years")


print("\nStarting simulation...")


# Run simulation
for step in range(total_steps):

    for planet in PLANETS:

        name = planet["name"]

        position = planet["position"]
        velocity = planet["velocity"]

        # Save current position
        trajectories[name].append(position.copy())

        # Calculate mechanical energy
        energy = calculate_mechanical_energy(
            planet["mass"],
            position,
            velocity
        )

        energy_history[name].append(energy)

        # Update position and velocity
        new_position, new_velocity = velocity_verlet_step(
            position,
            velocity,
            dt
        )

        planet["position"] = new_position
        planet["velocity"] = new_velocity


print("\nSimulation completed!")
print("Total planets:", len(PLANETS))
print("Simulation duration:", simulation_years, "years")

print("\nENERGY ERROR REPORT")
print("----------------------------")

for name, energies in energy_history.items():
    energies = np.array(energies)

    initial_energy = energies[0]

    relative_error = (
        np.abs(energies - initial_energy)
        / abs(initial_energy)
    ) * 100

    max_error = np.max(relative_error)

    print(f"{name}: {max_error:.10f}%")


# Show solar system animation
animate_solar_system(trajectories, PLANETS)

# Show energy analysis
plot_energy(energy_history)

plot_kepler_law(PLANETS)


print("\nEnergy analysis completed!")
export_planet_data(PLANETS)
print_planet_dashboard(PLANETS)
explore_planet(PLANETS)
