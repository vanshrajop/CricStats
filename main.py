import tkinter as tk


def calculate_strike_rate(runs, balls):
    if balls == 0:
        return None
    return round((runs / balls) * 100, 2)


def calculate_boundary_runs(fours, sixes):
    return (fours * 4) + (sixes * 6)


def calculate_boundary_percentage(runs, fours, sixes):
    boundary_runs = calculate_boundary_runs(fours, sixes)

    if boundary_runs > runs:
        raise ValueError("Boundary runs exceed total runs")

    if runs == 0:
        return None

    return round((boundary_runs / runs) * 100, 2)


def main():
    # Create window
    root = tk.Tk()
    root.title("CricStats")
    root.geometry("450x750")
    root.configure(bg="#102840")

    # Heading
    tk.Label(root, text="CricStats",
             font=("Arial", 28, "bold"),
             bg="#102840",
             fg="#60edbc").pack(pady=15)

    # Player name
    tk.Label(root, text="Player Name",
             bg="#102840", fg="white").pack()

    name = tk.Entry(root, font=("Arial", 14))
    name.pack(pady=8)

    # Runs
    tk.Label(root, text="Runs Scored",
             bg="#102840", fg="white").pack()

    runs = tk.Entry(root, font=("Arial", 14))
    runs.pack(pady=8)

    # Balls
    tk.Label(root, text="Balls Faced",
             bg="#102840", fg="white").pack()

    balls = tk.Entry(root, font=("Arial", 14))
    balls.pack(pady=8)

    # Fours
    tk.Label(root, text="Number of Fours",
             bg="#102840", fg="white").pack()

    fours = tk.Entry(root, font=("Arial", 14))
    fours.pack(pady=8)

    # Sixes
    tk.Label(root, text="Number of Sixes",
             bg="#102840", fg="white").pack()

    sixes = tk.Entry(root, font=("Arial", 14))
    sixes.pack(pady=8)

    # Calculate statistics
    def calculate():
        try:
            n = name.get().strip()
            r = int(runs.get())
            b = int(balls.get())
            f = int(fours.get())
            s = int(sixes.get())

            if not n:
                result.config(text="Enter player name")
                return

            if r < 0 or b < 0 or f < 0 or s < 0:
                result.config(text="Enter valid numbers")
                return

            # Calling independent functions
            sr = calculate_strike_rate(r, b)
            br = calculate_boundary_runs(f, s)

            if br > r:
                result.config(
                    text="Boundary runs exceed total runs"
                )
                return

            bp = calculate_boundary_percentage(r, f, s)

            sr_text = "N/A" if sr is None else f"{sr:.2f}"
            bp_text = "N/A" if bp is None else f"{bp:.2f}%"

            result.config(
                text=f"Player: {n}\n"
                     f"Runs: {r}\n"
                     f"Balls: {b}\n"
                     f"Fours: {f}\n"
                     f"Sixes: {s}\n"
                     f"Strike Rate: {sr_text}\n"
                     f"Boundary Runs: {br}\n"
                     f"Boundary Percentage: {bp_text}"
            )

        except ValueError:
            result.config(text="Please enter whole numbers")

    # Clear inputs
    def clear():
        name.delete(0, tk.END)
        runs.delete(0, tk.END)
        balls.delete(0, tk.END)
        fours.delete(0, tk.END)
        sixes.delete(0, tk.END)

        result.config(text="")

    # Calculate button
    tk.Button(root,
              text="Calculate",
              font=("Arial", 12, "bold"),
              bg="#60edbc",
              fg="#102840",
              width=20,
              command=calculate).pack(pady=10)

    # Clear button
    tk.Button(root,
              text="Clear",
              font=("Arial", 12),
              width=20,
              command=clear).pack(pady=5)

    # Result section
    result = tk.Label(root,
                      text="",
                      font=("Arial", 13, "bold"),
                      bg="#102840",
                      fg="#60edbc")

    result.pack(pady=15)

    root.mainloop()


if __name__ == "__main__":
    main()
