import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class DynamicsCalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Engineering Dynamics Calculator")
        self.root.geometry("820x520")
        self.root.resizable(False, False)

        # Left Panel: Inputs & Results
        control_frame = ttk.Frame(root, padding=15)
        control_frame.pack(side=tk.LEFT, fill=tk.Y)

        ttk.Label(
            control_frame,
            text="Projectile Motion Solver",
            font=("Segoe UI", 13, "bold"),
        ).pack(pady=(0, 12))

        self.v0_var = tk.StringVar(value="25")
        self.angle_var = tk.StringVar(value="45")
        self.y0_var = tk.StringVar(value="0")
        self.g_var = tk.StringVar(value="9.81")

        self._add_input(control_frame, "Initial Velocity v₀ (m/s):", self.v0_var)
        self._add_input(control_frame, "Launch Angle θ (degrees):", self.angle_var)
        self._add_input(control_frame, "Initial Height y₀ (m):", self.y0_var)
        self._add_input(control_frame, "Gravity g (m/s²):", self.g_var)

        ttk.Button(
            control_frame, text="Calculate & Plot", command=self.calculate
        ).pack(fill=tk.X, pady=12)

        self.result_text = tk.StringVar(value="Click Calculate to see results.")
        result_label = ttk.Label(
            control_frame,
            textvariable=self.result_text,
            font=("Consolas", 10),
            justify=tk.LEFT,
            relief=tk.SOLID,
            padding=8,
        )
        result_label.pack(fill=tk.X, pady=5)

        # Right Panel: Matplotlib Plot
        plot_frame = ttk.Frame(root, padding=10)
        plot_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.fig, self.ax = plt.subplots(figsize=(5.2, 4.4), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.fig, master=plot_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        self.calculate()

    def _add_input(self, parent, label_text, variable):
        ttk.Label(parent, text=label_text).pack(anchor=tk.W, pady=(4, 0))
        ttk.Entry(parent, textvariable=variable, width=25).pack(fill=tk.X, pady=(0, 6))

    def calculate(self):
        try:
            v0 = float(self.v0_var.get())
            angle_deg = float(self.angle_var.get())
            y0 = float(self.y0_var.get())
            g = float(self.g_var.get())

            if v0 < 0 or y0 < 0 or g <= 0:
                raise ValueError("Velocity and height must be >= 0; gravity must be > 0.")
        except ValueError as e:
            messagebox.showerror("Invalid Input", f"Please check your inputs:\n{e}")
            return

        theta = np.radians(angle_deg)
        vx = v0 * np.cos(theta)
        vy = v0 * np.sin(theta)

        # Time of flight using quadratic formula: y0 + vy*t - 0.5*g*t^2 = 0
        discriminant = vy**2 + 2 * g * y0
        t_flight = (vy + np.sqrt(discriminant)) / g

        max_height = y0 + (vy**2) / (2 * g) if vy > 0 else y0
        horizontal_range = vx * t_flight

        self.result_text.set(
            f"Time of Flight : {t_flight:.2f} s\n"
            f"Max Height     : {max_height:.2f} m\n"
            f"Range (X_max)  : {horizontal_range:.2f} m\n"
            f"Vx (constant)  : {vx:.2f} m/s\n"
            f"Vy₀ (initial)  : {vy:.2f} m/s"
        )

        # Generate trajectory points
        t = np.linspace(0, t_flight, 300)
        x = vx * t
        y = y0 + vy * t - 0.5 * g * t**2

        self.ax.clear()
        self.ax.plot(x, y, color="#1f77b4", linewidth=2.2, label="Trajectory")
        self.ax.set_title("Projectile Trajectory")
        self.ax.set_xlabel("Horizontal Distance x (m)")
        self.ax.set_ylabel("Vertical Height y (m)")
        self.ax.grid(True, linestyle="--", alpha=0.6)
        self.ax.set_ylim(bottom=0)
        self.ax.legend()
        self.fig.tight_layout()
        self.canvas.draw()


if __name__ == "__main__":
    root = tk.Tk()
    app = DynamicsCalculatorApp(root)
    root.mainloop()