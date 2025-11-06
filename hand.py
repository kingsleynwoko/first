import deck
import random
class Hands:
    def __init__(self):
        self.deckobject = deck.Decks()
        self.deckobject.deckhandle()
        self.deck = self.deckobject.popriver()
        self.x = 0
    def shuffle(self):
        random.shuffle(self.deck)
    def deal(self):
        self.hand = [self.deck.pop(), self.deck.pop()]
        return self.hand
    def river(self):
        self.river = [self.deck.pop(), self.deck.pop(), self.deck.pop(), self.deck.pop(), self.deck.pop()]
        return self.river