from card_deck import Deck, Card, evaluate_hand, blackjack_value
d = Deck()
assert len(d) == 52
d.shuffle()
hand = d.deal(5)
assert len(hand) == 5
flush_hand = [Card("A","♠"),Card("K","♠"),Card("Q","♠"),Card("J","♠"),Card("10","♠")]
score, name = evaluate_hand(flush_hand)
assert name == "flush" or name == "straight flush"
bj = [Card("A","♠"),Card("K","♥")]
assert blackjack_value(bj) == 21
print("Card deck tests passed")