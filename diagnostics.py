import csv
from planets import AU, G, SUN_MASS

import numpy as np

from planets import G, SUN_MASS


def calculate_mechanical_energy(mass, position, velocity):
    """
    Calculate the mechanical energy of a planet.

    Returns:
        Total mechanical energy in Joules.
    """

    distance = np.linalg.norm(position)
    speed_squared = np.dot(velocity, velocity)

    kinetic_energy = 0.5 * mass * speed_squared

    potential_energy = (
        -G * SUN_MASS * mass / distance
    )

    total_energy = kinetic_energy + potential_energy

    return total_energy
def export_planet_data(planets, filename="planetary_report.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Planet",
            "Distance (AU)",
            "Orbital Speed (km/s)",
            "Orbital Period (days)",
            "Orbital Period (years)"
        ])

        for planet in planets:
            name = planet["name"]
            distance = planet["distance"]

            speed = np.sqrt(G * SUN_MASS / distance)

            period = 2 * np.pi * np.sqrt(
                distance**3 / (G * SUN_MASS)
            )

            period_days = period / (24 * 3600)
            period_years = period / (365.25 * 24 * 3600)

            writer.writerow([
                name,
                distance / AU,
                speed / 1000,
                period_days,
                period_years
            ])

    print(f"\nPlanet data exported to {filename}")

def print_planet_dashboard(planets):
    print("\n" + "=" * 65)
    print("                 ORBIT LAB - PLANET DASHBOARD")
    print("=" * 65)

    for planet in planets:
        name = planet["name"]
        distance = planet["distance"] / AU

        speed = np.sqrt(G * SUN_MASS / planet["distance"])

        period = 2 * np.pi * np.sqrt(
            planet["distance"]**3 / (G * SUN_MASS)
        )

        period_years = period / (365.25 * 24 * 3600)

        print(f"\nPlanet: {name}")
        print(f"Distance: {distance:.3f} AU")
        print(f"Orbital Speed: {speed / 1000:.2f} km/s")
        print(f"Orbital Period: {period_years:.3f} years")
        print("-" * 40)

    print("=" * 65)


def explore_planet(planets):
    print("\n" + "=" * 45)
    print("          ORBIT LAB - PLANET EXPLORER")
    print("=" * 45)

    print("\nAvailable Planets:")

    for index, planet in enumerate(planets, start=1):
        print(f"{index}. {planet['name']}")

    print("\nEnter a number or planet name.")
    print("Type 'q' to return to the program.")

    while True:
        choice = input("\nSelect a planet: ").strip()

        if choice.lower() == "q":
            print("\nReturning to ORBIT LAB...")
            return

        selected_planet = None

        if choice.isdigit():
            index = int(choice) - 1

            if 0 <= index < len(planets):
                selected_planet = planets[index]

        else:
            for planet in planets:
                if planet["name"].lower() == choice.lower():
                    selected_planet = planet
                    break

        if selected_planet is None:
            print("Invalid selection. Try again.")
            continue

        name = selected_planet["name"]
        distance = selected_planet["distance"]
        mass = selected_planet["mass"]

        speed = np.sqrt(G * SUN_MASS / distance)

        period = 2 * np.pi * np.sqrt(
            distance**3 / (G * SUN_MASS)
        )

        period_days = period / (24 * 3600)
        period_years = period / (365.25 * 24 * 3600)

        print("\n" + "=" * 45)
        print(f"         PLANET REPORT: {name.upper()}")
        print("=" * 45)

        print(f"Mass: {mass:.3e} kg")
        print(f"Distance from Sun: {distance / AU:.3f} AU")
        print(f"Orbital Speed: {speed / 1000:.2f} km/s")
        print(f"Orbital Period: {period_days:.2f} days")
        print(f"Orbital Period: {period_years:.3f} years")

        print("=" * 45)
        print("You can select another planet or type 'q'.")
