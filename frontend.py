"""
Cricket Score Tracker - Frontend (Tkinter)
Data Structures (CS-511) Project
Run: python frontend.py
Backend logic main.py se aati hai:
 Queue = batting order, Stack = undo, Linked List = scorecard, Bubble Sort = top scorers
"""
import tkinter as tk
from tkinter import ttk, messagebox
from main import CricketScoreTracker

TEAM = ["Markram", "Ackerman", "Bedingham", "Bavuma", "de Zorzi",
        "Rickelton", "Mulder", "Jansen", "Rabada", "Paterson", "Nortje"]


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Cricket Score Tracker")
        self.geometry("880x560")
        self.configure(bg="#0b3d2e")
        self.tracker = CricketScoreTracker()
        for name in TEAM:
            self.tracker.add_player(name)
        self.tracker.start_innings()
        self.wicket_var = tk.BooleanVar(value=False)
        self._build()
        self.refresh("South Africa ki innings shuru hai.")

    def _build(self):
        tk.Label(self, text="🏏 CRICKET SCORE TRACKER", font=("Arial", 20, "bold"),
                 bg="#0b3d2e", fg="#ffd54f").pack(pady=10)
        self.score_label = tk.Label(self, text="", font=("Arial", 26, "bold"),
                                    bg="#0b3d2e", fg="white")
        self.score_label.pack()
        self.batsmen_label = tk.Label(self, text="", font=("Arial", 13),
                                      bg="#0b3d2e", fg="#c8e6c9")
        self.batsmen_label.pack(pady=4)

        frame = tk.Frame(self, bg="#0b3d2e")
        frame.pack(pady=10)
        tk.Label(frame, text="Runs:", font=("Arial", 12, "bold"),
                 bg="#0b3d2e", fg="white").grid(row=0, column=0, padx=4)
        for runs in range(7):
            tk.Button(frame, text=str(runs), width=5, font=("Arial", 14, "bold"),
                      bg="#ffd54f", command=lambda r=runs: self.ball(r)).grid(row=0, column=runs + 1, padx=3)
        tk.Checkbutton(frame, text="Wicket", variable=self.wicket_var,
                       font=("Arial", 12, "bold"), bg="#0b3d2e", fg="white",
                       selectcolor="#b71c1c", activebackground="#0b3d2e").grid(row=0, column=8, padx=8)

        btns = tk.Frame(self, bg="#0b3d2e")
        btns.pack(pady=6)
        for i, (text, cmd) in enumerate([
            ("↩ Undo Ball (Stack)", self.undo),
            ("Scorecard (Linked List)", self.show_scorecard),
            ("Top Scorers (Sorting)", self.show_top),
            ("Batting Order (Queue)", self.show_queue),
        ]):
            tk.Button(btns, text=text, font=("Arial", 11, "bold"), bg="#1565c0", fg="white",
                      command=cmd).grid(row=0, column=i, padx=4)

        self.output = tk.Text(self, height=14, width=86, font=("Consolas", 11),
                              bg="#102a1f", fg="#e8f5e9")
        self.output.pack(padx=12, pady=10, fill="both", expand=True)

    def refresh(self, message=""):
        t = self.tracker
        self.score_label.config(text=f"{t.total_runs}/{t.wickets}  ({t.overs_text()} overs)")
        striker = f"{t.striker.name} {t.striker.runs} ({t.striker.balls}) *" if t.striker else "-"
        non = f"{t.non_striker.name} {t.non_striker.runs} ({t.non_striker.balls})" if t.non_striker else "-"
        self.batsmen_label.config(text=f"Striker: {striker}    Non-striker: {non}")
        if message:
            self.output.delete("1.0", tk.END)
            self.output.insert(tk.END, message)

    def ball(self, runs):
        wicket = self.wicket_var.get()
        self.wicket_var.set(False)
        before = self.tracker.striker.name if self.tracker.striker else ""
        self.tracker.record_ball(runs, wicket)
        msg = f"Ball: {before} - {runs} run(s)" + (" - WICKET!" if wicket else "")
        self.refresh(msg)
        self.show_scorecard(keep_header=msg)

    def undo(self):
        self.tracker.undo_last_ball()
        self.refresh("Aakhri ball undo ho gayi (Stack se pop).")
        self.show_scorecard(keep_header="Aakhri ball undo ho gayi (Stack se pop).")

    def show_scorecard(self, keep_header=""):
        lines = [keep_header, "", f"{'Player':<16}{'Runs':<7}{'Balls':<7}{'4s':<5}{'6s':<5}Status", "-" * 52]
        temp = self.tracker.scorecard_head
        while temp is not None:
            status = "Did not bat" if not temp.has_batted else ("Out" if temp.out else "Not out")
            lines.append(f"{temp.name:<16}{temp.runs:<7}{temp.balls:<7}{temp.fours:<5}{temp.sixes:<5}{status}")
            temp = temp.next
        self.refresh()
        self.output.delete("1.0", tk.END)
        self.output.insert(tk.END, "\n".join(lines))

    def show_top(self):
        players, temp = [], self.tracker.scorecard_head
        while temp is not None:
            if temp.has_batted:
                players.append(temp)
            temp = temp.next
        n = len(players)  # Bubble sort
        for i in range(n - 1):
            for j in range(n - i - 1):
                if players[j].runs < players[j + 1].runs:
                    players[j], players[j + 1] = players[j + 1], players[j]
        text = "TOP SCORERS (Bubble Sort)\n\n" + "\n".join(
            f"{i}. {p.name} - {p.runs} runs ({p.balls} balls)" for i, p in enumerate(players, 1))
        self.refresh(text)

    def show_queue(self):
        names, temp = [], self.tracker.batting_queue.front
        while temp is not None:
            names.append(temp.player.name)
            temp = temp.next
        self.refresh("BATTING ORDER (Queue - FIFO)\n\n" + (" -> ".join(names) if names else "Koi batsman baqi nahi."))


if __name__ == "__main__":
    App().mainloop()
