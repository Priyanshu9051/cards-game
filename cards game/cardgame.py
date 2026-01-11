import tkinter as tk
from random import shuffle

# ---------------- CARD CLASSES ----------------
class Card:
    suits = ["Spades", "Hearts", "Diamonds", "Clubs"]
    values = [None, None, "2", "3", "4", "5", "6", "7",
              "8", "9", "10", "Jack", "Queen", "King", "Ace"]

    def __init__(self, v, s):
        self.value = v
        self.suit = s

    def __gt__(self, c2):
        if self.value > c2.value:
            return True
        if self.value == c2.value:
            return self.suit > c2.suit
        return False

    def __repr__(self):
        return f"{self.values[self.value]} of {self.suits[self.suit]}"


class Deck:
    def __init__(self):
        self.cards = []
        for i in range(2, 15):
            for j in range(4):
                self.cards.append(Card(i, j))
        shuffle(self.cards)

    def rm_card(self):
        if self.cards:
            return self.cards.pop()


# ---------------- GUI GAME ----------------
class WarGameGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("War Card Game")

        self.deck = Deck()
        self.p1_score = 0
        self.p2_score = 0

        # UI Components
        tk.Label(root, text="Player 1").grid(row=0, column=0)
        tk.Label(root, text="Player 2").grid(row=0, column=2)

        self.p1_card = tk.Label(root, text="---")
        self.p1_card.grid(row=1, column=0)

        self.p2_card = tk.Label(root, text="---")
        self.p2_card.grid(row=1, column=2)

        self.result = tk.Label(root, text="", fg="blue")
        self.result.grid(row=2, column=1)

        self.score = tk.Label(root, text="Score 0 : 0")
        self.score.grid(row=3, column=1)

        tk.Button(root, text="Draw Card", command=self.play_round).grid(row=4, column=1)
        tk.Button(root, text="Quit", command=root.quit).grid(row=5, column=1)

    def play_round(self):
        if len(self.deck.cards) < 2:
            self.result.config(text="Game Over")
            return

        c1 = self.deck.rm_card()
        c2 = self.deck.rm_card()

        self.p1_card.config(text=str(c1))
        self.p2_card.config(text=str(c2))

        if c1 > c2:
            self.p1_score += 1
            self.result.config(text="Player 1 wins this round")
        else:
            self.p2_score += 1
            self.result.config(text="Player 2 wins this round")

        self.score.config(text=f"Score {self.p1_score} : {self.p2_score}")


# ---------------- RUN APP ----------------
root = tk.Tk()
game = WarGameGUI(root)
root.mainloop()