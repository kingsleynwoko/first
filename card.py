class Card:
    def __init__(self, number, suit):
        self.number = number
        self.suit = suit

    def cardstrings(self):
            if self.number == 11:
                return "Jester"
            elif self.number == 12:
                return "Queen"
            elif self.number == 13:
                return "King"
            elif self.number == 1:
                return "Ace"
            else:
                return str(self.number)

    def __str__(self):
        
        return self.cardstrings() + " of " + self.suit