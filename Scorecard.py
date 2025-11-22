import tkinter as tk
from PIL import Image, ImageTk

# Team data: team name -> logo filename
teams = {
    "FC Kerala Strikers": "KeralaStrikerslogo.png",
    "TVM FC": "TVMFClogo.png",
    "Thrissur Kombans FC": "ThrissurKombanslogo.png",
    "Prime Galacticos FC": "PrimeGalacticoslogo.png",
    "A1 Sporting Club": "A1Sportinglogo.png",
    "Royal FC": "RoyalFClogo.png"
}

class ScoreboardApp:
    def __init__(self):
        self.team_a_name = None
        self.team_b_name = None
        self.team_a_logo_file = None
        self.team_b_logo_file = None
        self.score_a = 0
        self.score_b = 0

        # Start with team selection window
        self.selection_window = tk.Tk()
        self.selection_window.title("Select Teams")
        tk.Label(self.selection_window, text="Select Team A", font=("Arial", 16)).pack(pady=5)
        self.team_a_frame = tk.Frame(self.selection_window)
        self.team_a_frame.pack(pady=5)
        self.team_a_buttons = []
        for name in teams:
            btn = tk.Button(self.team_a_frame, text=name, width=20, command=lambda n=name: self.select_team("A", n))
            btn.pack(pady=2)
            self.team_a_buttons.append(btn)

        tk.Label(self.selection_window, text="Select Team B", font=("Arial", 16)).pack(pady=5)
        self.team_b_frame = tk.Frame(self.selection_window)
        self.team_b_frame.pack(pady=5)
        self.team_b_buttons = []
        for name in teams:
            btn = tk.Button(self.team_b_frame, text=name, width=20, command=lambda n=name: self.select_team("B", n))
            btn.pack(pady=2)
            self.team_b_buttons.append(btn)

        # Start match button
        self.start_button = tk.Button(self.selection_window, text="Start Match", state="disabled", command=self.start_match)
        self.start_button.pack(pady=10)

        self.selection_window.mainloop()

    def select_team(self, team_slot, team_name):
        if team_slot == "A":
            self.team_a_name = team_name
            self.team_a_logo_file = teams[team_name]
        elif team_slot == "B":
            self.team_b_name = team_name
            self.team_b_logo_file = teams[team_name]

        # Enable Start Match button only if both teams selected and different
        if self.team_a_name and self.team_b_name and self.team_a_name != self.team_b_name:
            self.start_button.config(state="normal")
        else:
            self.start_button.config(state="disabled")

    def start_match(self):
        # Close selection window
        self.selection_window.destroy()

        # Create overlay window first
        self.overlay = tk.Tk()
        self.overlay.title("Scoreboard Overlay")
        self.overlay.configure(bg="black")
        self.overlay.attributes("-topmost", True)
        # Optional: transparent background
        self.overlay.attributes("-transparentcolor", "black")

        # Load logos after creating root window
        self.logo_a_img = ImageTk.PhotoImage(Image.open(self.team_a_logo_file).resize((80, 80)))
        self.logo_b_img = ImageTk.PhotoImage(Image.open(self.team_b_logo_file).resize((80, 80)))

        # Overlay layout
        self.overlay_frame = tk.Frame(self.overlay, bg="black")
        self.overlay_frame.pack(padx=10, pady=10)
        tk.Label(self.overlay_frame, image=self.logo_a_img, bg="black").grid(row=0, column=0)
        self.score_label = tk.Label(
            self.overlay_frame,
            text=f"{self.score_a}  -  {self.score_b}",
            font=("Arial", 42, "bold"),
            fg="white",
            bg="black"
        )
        self.score_label.grid(row=0, column=1, padx=20)
        tk.Label(self.overlay_frame, image=self.logo_b_img, bg="black").grid(row=0, column=2)

        # Team names under logos
        tk.Label(self.overlay_frame, text=self.team_a_name, fg="white", bg="black", font=("Arial", 12)).grid(row=1, column=0)
        tk.Label(self.overlay_frame, text=self.team_b_name, fg="white", bg="black", font=("Arial", 12)).grid(row=1, column=2)

        # Control window
        self.control = tk.Toplevel(self.overlay)
        self.control.title("Scoreboard Control")
        self.control_frame = tk.Frame(self.control)
        self.control_frame.pack(pady=10, padx=10)

        tk.Button(self.control_frame, text=f"{self.team_a_name} +", command=self.inc_a, width=20).grid(row=0, column=0, padx=5, pady=5)
        tk.Button(self.control_frame, text=f"{self.team_a_name} -", command=self.dec_a, width=20).grid(row=0, column=1, padx=5, pady=5)
        tk.Button(self.control_frame, text=f"{self.team_b_name} +", command=self.inc_b, width=20).grid(row=1, column=0, padx=5, pady=5)
        tk.Button(self.control_frame, text=f"{self.team_b_name} -", command=self.dec_b, width=20).grid(row=1, column=1, padx=5, pady=5)

        # Start the GUI
        self.overlay.mainloop()

    # Update overlay display
    def update_overlay(self):
        self.score_label.config(text=f"{self.score_a}  -  {self.score_b}")

    def inc_a(self):
        self.score_a += 1
        self.update_overlay()

    def dec_a(self):
        if self.score_a > 0:
            self.score_a -= 1
        self.update_overlay()

    def inc_b(self):
        self.score_b += 1
        self.update_overlay()

    def dec_b(self):
        if self.score_b > 0:
            self.score_b -= 1
        self.update_overlay()


if __name__ == "__main__":
    ScoreboardApp()
