# 🌌 ORBIT LAB

### A Python-Based Solar System Simulator

ORBIT LAB is an educational astronomy and physics project built with Python. It simulates planetary motion around the Sun, analyzes mechanical energy conservation, and explores Kepler's Third Law through scientific calculations and visualizations.

## 🚀 Project Preview

### Solar System Animation

![ORBIT LAB Simulation](assets/orbit_simulation.gif)

![ORBIT LAB Solar System](assets/Solar_system.png)

## ✨ Features

- **Solar System Simulation:** Simulates the orbital motion of all eight planets.
- **Numerical Integration:** Uses the Velocity Verlet method.
- **Orbital Velocity:** Calculates planetary orbital speeds.
- **Energy Analysis:** Studies mechanical energy conservation.
- **Kepler's Third Law:** Visualizes the relationship between orbital distance and orbital period.
- **Planet Dashboard:** Displays planetary information.
- **Planet Explorer:** Allows users to select planets by name or number.
- **CSV Export:** Exports planetary data for further analysis.

## 🪐 Planets Included

Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, and Neptune.

## 🛠️ Technologies Used

- Python
- NumPy
- Matplotlib
- SciPy

## 📦 Installation

Clone the repository:
https://github.com/Ftmzahra-Hassani/Orbit_Lab



Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## ▶️ Run the Project

```bash
python main.py
```

## 🔬 Physics and Mathematical Model

ORBIT LAB uses Newton's law of universal gravitation:

\[
F = \frac{GMm}{r^2}
\]

Orbital velocity is calculated using:

\[
v = \sqrt{\frac{GM}{r}}
\]

Orbital period is calculated using:

\[
T = 2\pi\sqrt{\frac{r^3}{GM}}
\]

The project also investigates mechanical energy:

\[
E = K + U
\]

Where:

- \(K\) is kinetic energy.
- \(U\) is gravitational potential energy.

## ⚠️ Model Limitations

This project uses a simplified two-body orbital model:

- The Sun is treated as stationary.
- Planet-to-planet gravitational interactions are not included.
- Planetary orbits are initialized as circular.
- The simulation is educational and is not intended to provide high-precision astronomical predictions.

## 📁 Project Structure

```text
ORBIT_LAB/
├── assets/
│   ├── solar_system.png
│   └── orbit_simulation.gif
├── main.py
├── planets.py
├── physics.py
├── visualization.py
├── diagnostics.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🎯 Project Goals

ORBIT LAB was created to combine programming, physics, and astronomy in an interactive educational project.

It demonstrates how numerical methods and scientific computing can be used to explore planetary motion and fundamental physical laws.

## 📜 License

This project is licensed under the MIT License.

---

**Built with Python, Physics, and Curiosity. 🌍**
