import card
import random
class Decks:
    def __init__(self):
        self.deck = []
        self.CARDNUMS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
        self.CARDSUITS = ["Hearts", "Clubs", "Diamonds", "Spades"]
        self.x = 0
        self.y = 0
    def deckhandle(self):
        self.x=0
        self.y=0
        for self.x in self.CARDSUITS:
            for self.y in self.CARDNUMS:
                cardo = card.Card(self.y, self.x)
                self.deck.append(cardo)
        random.shuffle(self.deck)
        for z in self.deck:
            print(z)
    def popriver(self):
        self.river = [self.deck.pop(), self.deck.pop(), self.deck.pop(), self.deck.pop(), self.deck.pop()]
        return self.river
    def __str__(self):
        return self.deck