"""Window version of Human vs AI (tkinter). Run: python gui.py"""
import csv
import tkinter as tk
from board import Board, SIZE
from ai import Agent
from heuristics import HEURISTICS

CELL = 70
BG, LIGHT, DARK = "#1f3a4d", "#e8eef2", "#c5d3dc"
BLOCKED, LEGAL, HUMAN, AI = "#4a4a4a", "#8fd19e", "#1565c0", "#c62828"

class Game:
    def __init__(self, root):
        self.root, self.pending, self.over = root, None, True
        global CELL   # shrink the board so it fits small screens
        CELL = max(36, min(60, (root.winfo_screenheight() - 320) // SIZE))
        root.title("Isolation: Human vs AI")
        root.configure(bg=BG)
        root.resizable(False, False)
        bar = tk.Frame(root, bg=BG)
        bar.pack(padx=12, pady=10)
        self.name = tk.StringVar(value="Player")
        self.heuristic = tk.StringVar(value="territory")
        self.first = tk.BooleanVar(value=True)
        tk.Label(bar, text="Name", bg=BG, fg="white").pack(side="left")
        tk.Entry(bar, textvariable=self.name, width=10).pack(side="left", padx=4)
        tk.OptionMenu(bar, self.heuristic, *HEURISTICS).pack(side="left", padx=4)
        tk.Checkbutton(bar, text="I move first", variable=self.first).pack(side="left", padx=4)
        tk.Button(bar, text="New game", command=self.new_game).pack(side="left")
        self.status = tk.Label(root, bg=BG, fg="white", font=("Segoe UI", 12, "bold"))
        self.status.pack(pady=(0, 6))
        self.canvas = tk.Canvas(root, width=SIZE*CELL, height=SIZE*CELL, highlightthickness=0)
        self.canvas.pack(padx=12, pady=(0, 12))
        self.canvas.bind("<Button-1>", self.click)
        self.new_game()

    def new_game(self):
        if self.pending:
            self.root.after_cancel(self.pending)
            self.pending = None
        self.board, self.over = Board(), False
        self.human = 0 if self.first.get() else 1
        # lock the settings for this game, so the saved record stays correct
        self.opponent, self.first_move = self.heuristic.get(), self.first.get()
        self.agent = Agent(HEURISTICS[self.opponent], depth=3)
        self.next_turn()

    def next_turn(self):
        if not self.board.moves():
            self.finish()
        elif self.board.turn == self.human:
            self.status.config(text="Your turn: click a green square")
        else:
            self.status.config(text="AI is thinking...")
            self.pending = self.root.after(500, self.ai_move)
        self.draw()

    def ai_move(self):
        self.pending = None
        self.board = self.board.play(self.agent.choose(self.board))
        self.next_turn()

    def click(self, event):
        if self.over or self.board.turn != self.human:
            return
        move = (event.y // CELL, event.x // CELL)
        if move in self.board.moves():
            self.board = self.board.play(move)
            self.next_turn()

    def finish(self):
        self.over = True
        won = 1 - self.board.turn == self.human
        self.result = "You win!" if won else "You lose, AI wins"
        self.status.config(text=self.result)
        with open("human_results.csv", "a", newline="") as f:
            csv.writer(f).writerow([self.name.get().strip() or "Player", self.opponent,
                                    "first" if self.first_move else "second",
                                    "human" if won else "AI"])

    def draw(self):
        self.canvas.delete("all")
        legal = self.board.moves() if not self.over and self.board.turn == self.human else []
        for r in range(SIZE):
            for c in range(SIZE):
                x, y = c*CELL, r*CELL
                color = LIGHT if (r + c) % 2 == 0 else DARK
                if (r, c) in self.board.blocked:
                    color = BLOCKED
                if (r, c) in legal:
                    color = LEGAL
                self.canvas.create_rectangle(x, y, x+CELL, y+CELL, fill=color, outline="white")
        for player, pos in enumerate(self.board.pos):
            if pos:
                y, x = pos[0]*CELL, pos[1]*CELL
                mine = player == self.human
                self.canvas.create_oval(x+6, y+6, x+CELL-6, y+CELL-6,
                                        fill=HUMAN if mine else AI, outline="")
                self.canvas.create_text(x+CELL//2, y+CELL//2, text="You" if mine else "AI",
                                        fill="white", font=("Segoe UI", 13, "bold"))
        if self.over:   # big result banner across the board
            mid = SIZE*CELL//2
            self.canvas.create_rectangle(0, mid-35, SIZE*CELL, mid+35, fill="black", outline="")
            self.canvas.create_text(mid, mid, text=self.result, fill="yellow",
                                    font=("Segoe UI", 20, "bold"))

if __name__ == "__main__":
    root = tk.Tk()
    Game(root)
    root.mainloop()
