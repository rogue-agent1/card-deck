#!/usr/bin/env python3
"""Card deck and poker hand evaluator. Zero dependencies."""
import random, sys

SUITS = ["♠","♥","♦","♣"]
RANKS = ["2","3","4","5","6","7","8","9","10","J","Q","K","A"]
RANK_VALUES = {r: i for i, r in enumerate(RANKS)}

class Card:
    def __init__(self, rank, suit):
        self.rank = rank; self.suit = suit
    def __repr__(self): return f"{self.rank}{self.suit}"
    def __eq__(self, o): return self.rank==o.rank and self.suit==o.suit
    def __lt__(self, o): return RANK_VALUES[self.rank] < RANK_VALUES[o.rank]
    def value(self): return RANK_VALUES[self.rank]

class Deck:
    def __init__(self):
        self.cards = [Card(r,s) for s in SUITS for r in RANKS]
    def shuffle(self): random.shuffle(self.cards)
    def deal(self, n=1): return [self.cards.pop() for _ in range(min(n, len(self.cards)))]
    def __len__(self): return len(self.cards)

def evaluate_hand(cards):
    if len(cards) < 5: return (0, "incomplete")
    hand = sorted(cards, key=lambda c: c.value(), reverse=True)[:5]
    values = [c.value() for c in hand]
    suits = [c.suit for c in hand]
    counts = {}
    for v in values: counts[v] = counts.get(v, 0) + 1
    flush = len(set(suits)) == 1
    sorted_vals = sorted(set(values), reverse=True)
    straight = (len(sorted_vals) == 5 and sorted_vals[0]-sorted_vals[-1] == 4)
    if not straight and sorted_vals == [12,3,2,1,0]:
        straight = True  # wheel (A-2-3-4-5)
    freq = sorted(counts.values(), reverse=True)
    if straight and flush: return (8, "straight flush")
    if freq == [4,1]: return (7, "four of a kind")
    if freq == [3,2]: return (6, "full house")
    if flush: return (5, "flush")
    if straight: return (4, "straight")
    if freq == [3,1,1]: return (3, "three of a kind")
    if freq == [2,2,1]: return (2, "two pair")
    if freq == [2,1,1,1]: return (1, "pair")
    return (0, "high card")

def blackjack_value(cards):
    total = 0; aces = 0
    for c in cards:
        if c.rank == "A": aces += 1; total += 11
        elif c.rank in ("K","Q","J"): total += 10
        else: total += int(c.rank)
    while total > 21 and aces:
        total -= 10; aces -= 1
    return total

if __name__ == "__main__":
    d = Deck(); d.shuffle()
    hand = d.deal(5)
    print(f"Hand: {hand}")
    score, name = evaluate_hand(hand)
    print(f"Result: {name}")
