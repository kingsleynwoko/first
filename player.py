import deck
import random


class Hand:
    def __init__(self, cards):
        self.hand = cards
        self.active = True
        self.wallet = 0
    #     self.deckobject = deck.Decks()
    #     self.deckobject.deckhandle()
    #     self.deck = self.deckobject.popriver()
    #     self.x = 0

    
    def show_hand(self):
        for card in self.hand:
            print(card.__str__())

    def fold_hand(self, round, lb, bb):
        if round == 1:
            if lb == True:
                print("You cannot fold as a blind.")
                self.active = True
                return self.active
            elif bb == True:
                print("You cannot fold as a blind.")
                self.active = True
                return self.active
            else:
                print("Player folds.")
                self.active = False
        else:
            print("Player folds.")
            self.active = False

    def wallet(self, amount):
        self.wallet += amount
        return self.wallet




        
    # def shuffle(self):
    #     random.shuffle(self.deck)
    
    
    # def deal(self):
    #     self.hand = [self.deck.pop(), self.deck.pop()]
    #     return self.hand
    
    
    # def river(self):
    #     self.river = [self.deck.pop(), self.deck.pop(), self.deck.pop(), self.deck.pop(), self.deck.pop()]
    #     return self.river