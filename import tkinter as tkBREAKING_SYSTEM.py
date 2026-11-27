import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

def apply_brake():
    try:
        speed = float(speed_entry.get())
        decel = float(decel_entry.get())

        if speed <= 0 or decel <= 0:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Please enter positive numbers!"
        )
        return

    # Convert speed from km/h to m/s
    v = speed / 3.6

    # Calculate stopping time and distance
    stopping_time = v / decel
    stopping_distance = (v ** 2) / (2 * decel)

    # Generate simulation data
    times = [
        stopping_time * i / 100
        for i in range(101)
    ]

    speeds = [
        max(0, v - decel * t) * 3.6
        for t in times
    ]

    distances = [
        v * t - 0.5 * decel * t ** 2
        for t in times
    ]

    # Show calculated results
    result_label.config(
        text=(
            f"Stopping Time: {stopping_time:.2f} seconds\n"
            f"Stopping Distance: {stopping_distance:.2f} meters"
        )
    )

    # Create graphs
    fig, ax = plt.subplots(2, 1, figsize=(9, 7))

    ax[0].plot(times, speeds, linewidth=2,
               label="Vehicle Speed")
    ax[0].set_title("Speed vs Time")
    ax[0].set_xlabel("Time (Seconds)")
    ax[0].set_ylabel("Speed (km/h)")
    ax[0].grid(True)
    ax[0].legend()

    ax[1].plot(times, distances, linewidth=2,
               label="Distance Travelled")
    ax[1].set_title("Distance vs Time")
    ax[1].set_xlabel("Time (Seconds)")
    ax[1].set_ylabel("Distance (Meters)")
    ax[1].grid(True)
    ax[1].legend()

    plt.tight_layout()
    plt.show()


# Create main application window
root = tk.Tk()
root.title("Vehicle Braking System Simulation")
root.geometry("450x400")

# Project heading
tk.Label(
    root,
    text="VEHICLE BRAKING SYSTEM",
    font=("Arial", 18, "bold")
).pack(pady=20)

# Speed input
tk.Label(
    root,
    text="Initial Speed (km/h)"
).pack()

speed_entry = tk.Entry(root)
speed_entry.pack()
speed_entry.insert(0, "60")

# Deceleration input
tk.Label(
    root,
    text="Braking Deceleration (m/s²)"
).pack(pady=10)

decel_entry = tk.Entry(root)
decel_entry.pack()
decel_entry.insert(0, "6")

# Apply brake button
tk.Button(
    root,
    text="APPLY BRAKE",
    bg="red",
    fg="white",
    font=("Arial", 12, "bold"),
    command=apply_brake
).pack(pady=20)

# Result display
result_label = tk.Label(
    root,
    text="Waiting for Brake...",
    font=("Arial", 12)
)
result_label.pack(pady=10)

# Run application
root.mainloop()

