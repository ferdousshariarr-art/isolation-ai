"""Isola: Human vs AI. Run: python gui.py"""
import csv, random
import tkinter as tk
from board import Board, SIZE
from ai import Agent
from heuristics import HEURISTICS

LEVELS = {"Easy": (1, 0.6), "Medium": (1, 0.2), "Hard": (2, 0.0)}

class Game:
    def __init__(self, root):
        self.root, self.pending = root, None
        self.cell = max(36, min(60, (root.winfo_screenheight() - 320) // SIZE))
        root.title("Isola")
        bar = tk.Frame(root)
        bar.pack(padx=10, pady=8)
        self.name = tk.StringVar(value="Player")
        self.heuristic = tk.StringVar(value="territory")
        self.level = tk.StringVar(value="Easy")
        tk.Entry(bar, textvariable=self.name, width=10).pack(side="left")
        tk.OptionMenu(bar, self.heuristic, *HEURISTICS).pack(side="left")
        tk.OptionMenu(bar, self.level, *LEVELS).pack(side="left")
        tk.Button(bar, text="New game", command=self.new_game).pack(side="left")
        self.status = tk.Label(root, font=("Segoe UI", 12, "bold"))
        self.status.pack()
        side = SIZE * self.cell
        self.canvas = tk.Canvas(root, width=side, height=side, highlightthickness=0)
        self.canvas.pack(padx=10, pady=10)
        self.canvas.bind("<Button-1>", self.click)
        self.new_game()

    def new_game(self):
        if self.pending:
            self.root.after_cancel(self.pending)
            self.pending = None
        self.board, self.phase = Board(), "move"   # you are player 0, at the top
        self.opponent, self.difficulty = self.heuristic.get(), self.level.get()
        depth, self.randomness = LEVELS[self.difficulty]
        self.agent = Agent(HEURISTICS[self.opponent], depth)
        self.next_turn()

    def next_turn(self):
        if not self.board.steps(self.board.turn):
            won = self.board.turn == 1
            self.phase = "over"
            self.status.config(text="You win!" if won else "You lose, AI wins")
            with open("human_results.csv", "a", newline="") as f:
                csv.writer(f).writerow([self.name.get(), self.opponent, self.difficulty,
                                        "human" if won else "AI"])
        elif self.board.turn == 0:
            self.phase = "move"
            self.status.config(text="Step 1: move to a green square")
        else:
            self.phase = "wait"
            self.status.config(text="AI is thinking...")
            self.pending = self.root.after(600, self.ai_move)
        self.draw()

    def ai_move(self):
        self.pending = None
        if random.random() < self.randomness:
            move = random.choice(self.board.moves())
        else:
            move = self.agent.choose(self.board)
        self.board = self.board.play(move)
        self.next_turn()

    def click(self, event):
        sq = (event.y // self.cell, event.x // self.cell)
        if self.phase == "move" and sq in self.board.steps(0):
            self.board, self.phase = self.board.step(sq), "block"
            self.status.config(text="Step 2: click any empty square to block it")
            self.draw()
        elif self.phase == "block" and self.board.free(sq):
            self.board = self.board.block(sq)
            self.next_turn()

    def draw(self):
        self.canvas.delete("all")
        n = self.cell
        legal = self.board.steps(0) if self.phase == "move" else []
        for r in range(SIZE):
            for c in range(SIZE):
                color = "#4a4a4a" if (r, c) in self.board.blocked else (
                    "#8fd19e" if (r, c) in legal else "#e8eef2")
                self.canvas.create_rectangle(c*n, r*n, (c+1)*n, (r+1)*n, fill=color, outline="gray")
        for (r, c), color, label in zip(self.board.pos, ("#1565c0", "#c62828"), ("You", "AI")):
            self.canvas.create_oval(c*n+6, r*n+6, (c+1)*n-6, (r+1)*n-6, fill=color, outline="")
            self.canvas.create_text(c*n+n//2, r*n+n//2, text=label, fill="white")

if __name__ == "__main__":
    root = tk.Tk()
    Game(root)
    root.mainloop()
