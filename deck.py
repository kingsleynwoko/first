import card
import random

class Deck:
    def __init__(self):
        self.deck = []
        self.CARDNUMS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
        self.CARDSUITS = ["Hearts", "Clubs", "Diamonds", "Spades"]
        self.x = 0
        self.y = 0
        for self.x in self.CARDSUITS:
            for self.y in self.CARDNUMS:
                cardo = card.Card(self.y, self.x)
                self.deck.append(cardo)
        # for z in self.deck:
        #     print(z)


    def shuffle(self):
        random.shuffle(self.deck)
        # for z in self.deck:
        #     print(z)

    def deal_card(self, num):
        cards = []
        for x in range(num):
            cards.append(self.deck.pop())
        # print(card.__str__())
        return cards


    def pop_river(self):
        print("River Cards")
        return self.deal_card(5)
    
    
    def show_deck(self):
        for card in self.deck:
            print(card.__str__())


    def show_cards(self, cards):
        for card in cards:
            print(card.__str__())
