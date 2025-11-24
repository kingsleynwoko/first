import deck
import random


class Hand:
    def __init__(self, cards):
        self.hand = cards
    #     self.deckobject = deck.Decks()
    #     self.deckobject.deckhandle()
    #     self.deck = self.deckobject.popriver()
    #     self.x = 0

    
    def show_hand(self):
        for card in self.hand:
            print(card.__str__())

    def fold_hand(self):
        print("Player folds.")

    # def shuffle(self):
    #     random.shuffle(self.deck)
    
    
    # def deal(self):
    #     self.hand = [self.deck.pop(), self.deck.pop()]
    #     return self.hand
    
    
    # def river(self):
    #     self.river = [self.deck.pop(), self.deck.pop(), self.deck.pop(), self.deck.pop(), self.deck.pop()]
    #     return self.river