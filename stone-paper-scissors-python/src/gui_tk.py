"""
Tkinter GUI for Stone-Paper-Scissors.
Run: python src/gui_tk.py
"""
import tkinter as tk
from tkinter import ttk
from game import Scoreboard, random_choice

CHOICES = ["stone", "paper", "scissor"]

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Stone · Paper · Scissors")
        self.geometry("520x480")
        self.resizable(False, False)
        self.sb = Scoreboard()
        self._build_ui()

    def _build_ui(self):
        header = ttk.Label(self, text="Stone · Paper · Scissors", font=("Segoe UI", 18, "bold"))
        header.pack(pady=10)

        # Score frame
        score_frame = ttk.Frame(self, padding=10)
        score_frame.pack(fill="x", padx=12)

        self.player_var = tk.StringVar(value="You: 0")
        self.comp_var = tk.StringVar(value="Computer: 0")
        self.draw_var = tk.StringVar(value="Draws: 0")

        ttk.Label(score_frame, textvariable=self.player_var).grid(row=0, column=0, padx=6, pady=4, sticky="w")
        ttk.Label(score_frame, textvariable=self.comp_var).grid(row=0, column=1, padx=6, pady=4, sticky="w")
        ttk.Label(score_frame, textvariable=self.draw_var).grid(row=0, column=2, padx=6, pady=4, sticky="w")

        # Buttons
        btn_frame = ttk.Frame(self, padding=10)
        btn_frame.pack(pady=8)
        for c in CHOICES:
            ttk.Button(btn_frame, text=c.capitalize(), command=lambda x=c: self.play_round(x)).pack(side="left", padx=8)

        # Feedback
        self.result_var = tk.StringVar(value="Make your move!")
        ttk.Label(self, textvariable=self.result_var, font=("Segoe UI", 12)).pack(pady=6)

        # History
        hist_frame = ttk.LabelFrame(self, text="Round History", padding=8)
        hist_frame.pack(fill="both", expand=True, padx=12, pady=8)

        self.history_box = tk.Listbox(hist_frame, height=10)
        self.history_box.pack(fill="both", expand=True)

        # Controls
        ctrl = ttk.Frame(self, padding=8)
        ctrl.pack(fill="x", padx=12, pady=6)
        ttk.Button(ctrl, text="Reset", command=self.reset).pack(side="left")
        ttk.Button(ctrl, text="Quit", command=self.destroy).pack(side="right")

        # Style polish
        try:
            self.tk.call("tk", "scaling", 1.15)
        except tk.TclError:
            pass

    def play_round(self, player_choice: str):
        comp = random_choice()
        rr = self.sb.record(player_choice, comp)
        self._refresh_labels()
        self.result_var.set(f"You: {rr.player} | Computer: {rr.computer}  →  {rr.result.upper()}")
        self.history_box.insert(0, f"{rr.player} vs {rr.computer} → {rr.result}")

    def _refresh_labels(self):
        self.player_var.set(f"You: {self.sb.player}")
        self.comp_var.set(f"Computer: {self.sb.computer}")
        self.draw_var.set(f"Draws: {self.sb.draws}")

    def reset(self):
        self.sb.reset()
        self._refresh_labels()
        self.result_var.set("Scores reset. Make your move!")
        self.history_box.delete(0, tk.END)

def main():
    App().mainloop()

if __name__ == "__main__":
    main()
