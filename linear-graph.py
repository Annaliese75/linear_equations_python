import numpy as np
import matplotlib.pyplot as plt

def plot_linear_system(a1, b1, c1, a2, b2, c2):
    """
    Solve and plot the system:
      a1*x + b1*y = c1
      a2*x + b2*y = c2
    """
    # Coefficient matrices
    A = np.array([[a1, b1], [a2, b2]])
    B = np.array([c1, c2])

    try:
        # Solve system of equations
        solution = np.linalg.solve(A, B)
        x_int, y_int = solution
    except np.linalg.LinAlgError:
        solution = None

    # Plot lines
    x_vals = np.linspace(-10, 10, 400)
    
    # Line 1: rearrange to y = (c1 - a1*x)/b1 if b1 != 0
    if b1 != 0:
        y1 = (c1 - a1*x_vals) / b1
        plt.plot(x_vals, y1, label=f"{a1}x + {b1}y = {c1}")
    else:
        plt.axvline(x=c1/a1, label=f"{a1}x = {c1}")

    # Line 2
    if b2 != 0:
        y2 = (c2 - a2*x_vals) / b2
        plt.plot(x_vals, y2, label=f"{a2}x + {b2}y = {c2}")
    else:
        plt.axvline(x=c2/a2, label=f"{a2}x = {c2}")

    # Add intersection point if it exists
    if solution is not None:
        plt.scatter(x_int, y_int, color="red", zorder=5)
        plt.text(x_int, y_int, f"({x_int:.2f}, {y_int:.2f})", fontsize=9, ha="left")

    # Add axes
    plt.axhline(0, color="black", linewidth=0.5)
    plt.axvline(0, color="black", linewidth=0.5)

    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Graph of Linear System")
    plt.show()


# Example: equations
# 2x + y = 5
# -x + 2y = 4
plot_linear_system(2, 1, 5, -1, 2, 4)
