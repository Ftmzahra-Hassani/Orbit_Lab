

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.widgets import Button, Slider

from planets import AU


def animate_solar_system(trajectories, planets):

    # Convert positions to AU
    positions = {
        name: np.array(path) / AU
        for name, path in trajectories.items()
    }

    # Create figure
    fig, ax = plt.subplots(figsize=(12, 10))

    fig.patch.set_facecolor("#101522")
    ax.set_facecolor("#101522")

    plt.subplots_adjust(bottom=0.20)

    ax.set_xlim(-32, 32)
    ax.set_ylim(-32, 32)
    ax.set_aspect("equal")

    ax.set_title(
        "ORBIT LAB - Interactive Solar System",
        color="white",
        fontsize=17,
        pad=15
    )

    ax.set_xlabel("Distance X (AU)", color="white")
    ax.set_ylabel("Distance Y (AU)", color="white")

    ax.tick_params(colors="white")
    ax.grid(color="gray", alpha=0.2)

    # Draw the Sun
    ax.scatter(
        0, 0,
        color="orange",
        s=350,
        zorder=5
    )

    ax.text(
        0.8, 0.8,
        "SUN",
        color="orange",
        fontsize=10
    )

    # Store graphical objects
    planet_graphics = {}

    for planet in planets:

        name = planet["name"]
        color = planet["color"]

        trail, = ax.plot(
            [],
            [],
            color=color,
            linewidth=1,
            alpha=0.6
        )

        body, = ax.plot(
            [],
            [],
            marker="o",
            linestyle="None",
            color=color,
            markersize=7
        )

        label = ax.text(
            0, 0,
            "",
            color=color,
            fontsize=8
        )

        planet_graphics[name] = {
            "trail": trail,
            "body": body,
            "label": label
        }

    # Animation update
    def update(frame):

        for name, path in positions.items():

            start = max(0, frame - 60)

            x = path[:, 0]
            y = path[:, 1]

            current_x = x[frame]
            current_y = y[frame]

            distance = np.sqrt(
                current_x**2 + current_y**2
            )

            graphics = planet_graphics[name]

            graphics["trail"].set_data(
                x[start:frame + 1],
                y[start:frame + 1]
            )

            graphics["body"].set_data(
                [current_x],
                [current_y]
            )

            graphics["label"].set_position(
                (current_x + 0.3, current_y + 0.3)
            )

            graphics["label"].set_text(
                f"{name} ({distance:.2f} AU)"
            )

        return [
            artist
            for graphics in planet_graphics.values()
            for artist in graphics.values()
        ]

    # Create animation
    frame_step = 24

    frames = range(
        0,
        len(next(iter(positions.values()))),
        frame_step
    )

    animation = FuncAnimation(
        fig,
        update,
        frames=frames,
        interval=30,
        blit=False,
        repeat=True
    )
        # Save animation as GIF
    assets_folder = Path("assets")
    assets_folder.mkdir(exist_ok=True)

    animation.save(
    str(assets_folder / "orbit_simulation.gif"),
    writer="pillow",
    fps=10,
    dpi=60,
    savefig_kwargs={"facecolor": "#101522"}
)

    print("GIF successfully saved!")

    # Playback speed slider
    slider_ax = fig.add_axes(
        [0.20, 0.09, 0.55, 0.035]
    )

    speed_slider = Slider(
        slider_ax,
        "Speed",
        0.5,
        5.0,
        valinit=1.0,
        valstep=0.5,
        color="royalblue"
    )

    def change_speed(value):

        animation.event_source.interval = max(
            1,
            int(30 / value)
        )

    speed_slider.on_changed(change_speed)

    # Pause and resume button
    button_ax = fig.add_axes(
        [0.80, 0.065, 0.12, 0.07]
    )

    pause_button = Button(
        button_ax,
        "Pause"
    )

    paused = {"value": False}

    def toggle_animation(event):

        if paused["value"]:

            animation.event_source.start()

            pause_button.label.set_text("Pause")

            paused["value"] = False

        else:

            animation.event_source.stop()

            pause_button.label.set_text("Resume")

            paused["value"] = True

    pause_button.on_clicked(toggle_animation)

    plt.show()

    return animation

def plot_energy(energy_history):

    plt.figure(figsize=(11, 6))

    for name, energies in energy_history.items():

        energies = np.array(energies)

        initial_energy = energies[0]

        relative_change = (
            (energies - initial_energy)
            / abs(initial_energy)
        ) * 100

        plt.plot(
            relative_change,
            label=name
        )

    plt.title("ORBIT LAB - Energy Conservation")

    plt.xlabel("Simulation Step")

    plt.ylabel("Relative Energy Change (%)")

    plt.grid(alpha=0.3)

    plt.legend()

    plt.tight_layout()

    plt.show()

def plot_kepler_law(planets):
    distances = []
    periods = []

    for planet in planets:
        distance_au = planet["distance"] / AU
        period_seconds = 2 * np.pi * np.sqrt(
            planet["distance"]**3 / (6.67430e-11 * 1.989e30)
        )
        period_years = period_seconds / (365.25 * 24 * 3600)

        distances.append(distance_au)
        periods.append(period_years)

    plt.figure(figsize=(10, 6))

    plt.loglog(
        distances,
        periods,
        "o-",
        label="Planetary Data"
    )

    plt.title("ORBIT LAB - Kepler's Third Law")
    plt.xlabel("Distance from Sun (AU)")
    plt.ylabel("Orbital Period (Years)")

    plt.grid(True, which="both", alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.show()
