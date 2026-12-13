# Physical constants

G = 6.67430e-11

SUN_MASS = 1.989e30

AU = 1.496e11
PLANETS = [

    {
        "name": "Mercury",
        "mass": 3.3011e23,
        "distance": 0.387 * AU,
        "color": "gray"
    },

    {
        "name": "Venus",
        "mass": 4.8675e24,
        "distance": 0.723 * AU,
        "color": "orange"
    },

    {
        "name": "Earth",
        "mass": 5.972e24,
        "distance": 1.0 * AU,
        "color": "blue"
    },

    {
        "name": "Mars",
        "mass": 6.417e23,
        "distance": 1.524 * AU,
        "color": "red"
    },

    {
        "name": "Jupiter",
        "mass": 1.898e27,
        "distance": 5.203 * AU,
        "color": "orange"
    },

    {
        "name": "Saturn",
        "mass": 5.683e26,
        "distance": 9.537 * AU,
        "color": "gold"
    },

    {
        "name": "Uranus",
        "mass": 8.681e25,
        "distance": 19.191 * AU,
        "color": "cyan"
    },

    {
        "name": "Neptune",
        "mass": 1.024e26,
        "distance": 30.07 * AU,
        "color": "royalblue"
    }

]
if __name__ == "__main__":

    print("ORBIT LAB - Solar System")

    for planet in PLANETS:
        print(planet["name"])

    print("Total planets:", len(PLANETS))