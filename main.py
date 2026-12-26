"""
Cricket Score Tracker
Data Structures (CS-511) Project
Student: Anns, BS AI 3rd Semester
University of Layyah (Main Campus)

Data structures used (all implemented from scratch):
 1. Queue       -> batting order (next batsman comes first-in-first-out)
 2. Stack       -> ball-by-ball history, so the last ball can be UNDONE
 3. Linked List -> the scorecard (one node per player)
 4. Sorting     -> top scorers list (bubble sort)
"""


# ---------- Scorecard node (Linked List) ----------
class Player:
    """One node of the scorecard linked list."""

    def __init__(self, name):
        self.name = name
        self.runs = 0
        self.balls = 0
        self.fours = 0
        self.sixes = 0
        self.out = False
        self.has_batted = False
        self.next = None  # next player in the scorecard


# ---------- Queue (batting order) ----------
class QueueNode:
    def __init__(self, player):
        self.player = player
        self.next = None


class BattingQueue:
    """FIFO queue: jo batsman order mein pehle hai, wohi agla aata hai."""

    def __init__(self):
        self.front = None
        self.rear = None

    def is_empty(self):
        return self.front is None

    def enqueue(self, player):
        """Add a batsman at the end of the batting order. O(1)"""
        node = QueueNode(player)
        if self.rear is None:
            self.front = self.rear = node
        else:
            self.rear.next = node
            self.rear = node

    def dequeue(self):
        """Take the next batsman from the front. O(1)"""
        if self.front is None:
            return None
        player = self.front.player
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        return player

    def push_front(self, player):
        """Put a batsman back at the front (used by Undo). O(1)"""
        node = QueueNode(player)
        node.next = self.front
        self.front = node
        if self.rear is None:
            self.rear = node

    def display(self):
        if self.is_empty():
            print("Batting order mein ab koi batsman baqi nahi.")
            return
        names = []
        temp = self.front
        while temp is not None:
            names.append(temp.player.name)
            temp = temp.next
        print("Agla batting order: " + " -> ".join(names))


# ---------- Stack (ball history for Undo) ----------
class BallEvent:
    """Ek ball ki poori maloomat, taake undo par purani state wapas aa sake."""

    def __init__(self, runs, wicket, striker_before, non_striker_before):
        self.runs = runs
        self.wicket = wicket
        self.striker_before = striker_before
        self.non_striker_before = non_striker_before
        self.new_batsman = None  # wicket ke baad aane wala batsman
        self.next = None


class BallStack:
    """LIFO stack: sab se aakhri ball sab se pehle undo hoti hai."""

    def __init__(self):
        self.top = None

    def is_empty(self):
        return self.top is None

    def push(self, event):
        """Push the latest ball on top of the stack. O(1)"""
        event.next = self.top
        self.top = event

    def pop(self):
        """Pop the latest ball (Undo). O(1)"""
        if self.top is None:
            return None
        event = self.top
        self.top = self.top.next
        return event


# ---------- Match ----------
class CricketScoreTracker:
    def __init__(self):
        self.scorecard_head = None  # linked list of all players
        self.batting_queue = BattingQueue()
        self.ball_history = BallStack()
        self.striker = None
        self.non_striker = None
        self.total_runs = 0
        self.wickets = 0
        self.legal_balls = 0
        self.target = 0        # 0 means no target set
        self.total_overs = 20  # default T20

    def add_player(self, name):
        """Add a player to the scorecard linked list and batting queue. O(n)"""
        player = Player(name)
        if self.scorecard_head is None:
            self.scorecard_head = player
        else:
            temp = self.scorecard_head
            while temp.next is not None:
                temp = temp.next
            temp.next = player
        self.batting_queue.enqueue(player)
        return player

    def start_innings(self):
        """Bring the first two batsmen to the crease."""
        self.striker = self.batting_queue.dequeue()
        self.non_striker = self.batting_queue.dequeue()
        if self.striker:
            self.striker.has_batted = True
        if self.non_striker:
            self.non_striker.has_batted = True

    def overs_text(self):
        return f"{self.legal_balls // 6}.{self.legal_balls % 6}"

    def show_score(self):
        line = f"\nScore: {self.total_runs}/{self.wickets}  ({self.overs_text()} overs)"
        if self.legal_balls > 0:
            run_rate = self.total_runs / (self.legal_balls / 6)
            line += f"  Run Rate: {run_rate:.2f}"
        print(line)
        if self.striker:
            print(f"Striker: {self.striker.name} {self.striker.runs} ({self.striker.balls})")
        if self.non_striker:
            print(f"Non-striker: {self.non_striker.name} {self.non_striker.runs} ({self.non_striker.balls})")
        if self.target > 0:
            if self.total_runs >= self.target:
                print("Target achieve ho gaya, team jeet gayi!")
            else:
                balls_left = self.total_overs * 6 - self.legal_balls
                msg = f"Jeet ke liye {self.target - self.total_runs} runs chahiye"
                if balls_left > 0:
                    required = (self.target - self.total_runs) / (balls_left / 6)
                    msg += f", {balls_left} balls baqi, required run rate {required:.2f}"
                print(msg)

    def record_ball(self, runs, wicket):
        """Record one ball and push it on the stack so it can be undone."""
        if self.striker is None or self.wickets >= 10:
            print("Innings khatam ho chuki hai.")
            return
        if runs < 0 or runs > 6:
            print("Runs 0 se 6 ke darmiyan honay chahiye.")
            return

        event = BallEvent(runs, wicket, self.striker, self.non_striker)

        self.total_runs += runs
        self.legal_balls += 1
        self.striker.runs += runs
        self.striker.balls += 1
        if runs == 4:
            self.striker.fours += 1
        if runs == 6:
            self.striker.sixes += 1

        if wicket:
            self.striker.out = True
            self.wickets += 1
            print(f"WICKET! {self.striker.name} out ho gaya.")
            if self.wickets < 10:
                next_batsman = self.batting_queue.dequeue()
                event.new_batsman = next_batsman
                self.striker = next_batsman
                if self.striker:
                    self.striker.has_batted = True
                    print(f"Naya batsman: {self.striker.name}")
            else:
                self.striker = None
                print("Team all out ho gayi.")
        elif runs % 2 == 1:
            # Odd runs = strike change
            self.striker, self.non_striker = self.non_striker, self.striker

        # Over complete: batsmen change ends
        if self.legal_balls % 6 == 0 and self.striker and self.non_striker:
            self.striker, self.non_striker = self.non_striker, self.striker
            print("Over khatam ho gaya.")

        self.ball_history.push(event)
        self.show_score()

    def undo_last_ball(self):
        """Undo the last ball using the stack (LIFO)."""
        event = self.ball_history.pop()
        if event is None:
            print("Undo karne ke liye koi ball nahi hai.")
            return

        self.total_runs -= event.runs
        self.legal_balls -= 1
        striker = event.striker_before
        striker.runs -= event.runs
        striker.balls -= 1
        if event.runs == 4:
            striker.fours -= 1
        if event.runs == 6:
            striker.sixes -= 1

        if event.wicket:
            self.wickets -= 1
            striker.out = False
            if event.new_batsman is not None:
                event.new_batsman.has_batted = False
                # Naya batsman wapas batting order ke front par
                self.batting_queue.push_front(event.new_batsman)

        self.striker = event.striker_before
        self.non_striker = event.non_striker_before
        print("Aakhri ball undo ho gayi.")
        self.show_score()

    def show_scorecard(self):
        """Display the full scorecard by traversing the linked list. O(n)"""
        print("\n===== SCORECARD =====")
        print(f"{'Player':<18}{'Runs':<8}{'Balls':<8}{'4s':<6}{'6s':<6}{'S/R':<10}Status")
        print("-" * 60)
        temp = self.scorecard_head
        while temp is not None:
            strike_rate = (temp.runs * 100 / temp.balls) if temp.balls > 0 else 0
            if not temp.has_batted:
                status = "Did not bat"
            elif temp.out:
                status = "Out"
            else:
                status = "Not out"
            print(f"{temp.name:<18}{temp.runs:<8}{temp.balls:<8}{temp.fours:<6}"
                  f"{temp.sixes:<6}{strike_rate:<10.1f}{status}")
            temp = temp.next
        self.show_score()

    def show_top_scorers(self):
        """Top scorers using bubble sort. O(n^2)"""
        players = []
        temp = self.scorecard_head
        while temp is not None:
            if temp.has_batted:
                players.append(temp)
            temp = temp.next

        # Bubble sort: zyada runs wala pehle
        n = len(players)
        for i in range(n - 1):
            for j in range(n - i - 1):
                if players[j].runs < players[j + 1].runs:
                    players[j], players[j + 1] = players[j + 1], players[j]

        print("\n===== TOP SCORERS =====")
        for i, player in enumerate(players, start=1):
            print(f"{i}. {player.name} - {player.runs} runs ({player.balls} balls)")


def main():
    tracker = CricketScoreTracker()

    # Sample team: South Africa (Anns ki favorite team) taake demo foran chal sake
    for name in ["Markram", "Ackerman", "Bedingham", "Bavuma", "de Zorzi",
                 "Rickelton", "Mulder", "Jansen", "Rabada", "Paterson", "Nortje"]:
        tracker.add_player(name)
    tracker.start_innings()

    print("===== CRICKET SCORE TRACKER =====")
    print("South Africa ki innings shuru hai. Markram aur Ackerman crease par hain.")
    tracker.show_score()

    while True:
        print("\n1. Ball record karo")
        print("2. Aakhri ball UNDO karo (Stack)")
        print("3. Scorecard dekho (Linked List)")
        print("4. Top scorers dekho (Sorting)")
        print("5. Batting order dekho (Queue)")
        print("6. Target aur overs set karo")
        print("7. Naya player batting order mein add karo")
        print("0. Exit")
        choice = input("Choice likhen: ").strip()

        if choice == "1":
            runs = int(input("Is ball par kitne runs? (0-6): "))
            wicket = input("Wicket giri? (1 = haan, 0 = nahi): ").strip() == "1"
            tracker.record_ball(runs, wicket)
        elif choice == "2":
            tracker.undo_last_ball()
        elif choice == "3":
            tracker.show_scorecard()
        elif choice == "4":
            tracker.show_top_scorers()
        elif choice == "5":
            tracker.batting_queue.display()
        elif choice == "6":
            tracker.target = int(input("Target likhen: "))
            tracker.total_overs = int(input("Total overs likhen: "))
            tracker.show_score()
        elif choice == "7":
            name = input("Player ka naam likhen: ").strip()
            tracker.add_player(name)
            print(f"{name} batting order mein add ho gaya.")
        elif choice == "0":
            break
        else:
            print("Ghalat choice, dobara try karen.")

    print(f"\nFinal score: {tracker.total_runs}/{tracker.wickets} "
          f"({tracker.overs_text()} overs)\nAllah Hafiz!")


if __name__ == "__main__":
    main()
