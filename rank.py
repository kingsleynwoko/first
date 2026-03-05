import card
import player
import deck
import re

class Ranks:
    def __init__(self):
        self.numbers = [1,2,3,4,5,6,7,8,9,10,11,12,13]
        self.suits = ["Heart","Club","Diamond","Spade"]
        self.suitsymbols = ["♥","♣","♦","♠"]
        self.numbersandroyals = ["Ace",2,3,4,5,6,7,8,9,10,"Jack","Queen","King"]
        self.numcardspertype = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        self.numcardspersuit = [0, 0, 0, 0]
        self.ranks = ["High Card","One Pair","Two Pair","Three of a Kind","Straight","Flush","Full House","Four of a Kind","Straight Flush","Royal Flush"]
    def hand_ranks(self, hand, river):
        combined_hand = river
        combined_hand.append(hand.hand[0])
        combined_hand.append(hand.hand[1])
        indices = 0
        indices2 = 0
        patternroyals = '(Jack|Queen|King|Ace)'
        playerhandparsed = []
        playerhandparsed.append(combined_hand[0])
        while indices < 13:
            pattern = self.numbersandroyals[indices].__str__() + "{1}"
            print(pattern)
            for card in combined_hand:
                if re.search(pattern, card.__str__()):
                    self.numcardspertype[indices] += 1
            indices += 1
        while indices2 < 4:
            pattern2 = self.suits[indices2] + "{1}"
            print(pattern2)
            for card in combined_hand:
                if re.search(pattern2, card.__str__()):
                    self.numcardspersuit[indices2] += 1
            indices2 += 1
        print(self.numcardspersuit)
        print(self.numcardspertype)
    def show_ranks(self):
        #use match to do this
        self.straightpossible = False
        self.straights = 0
        for cnums in self.numcardspertype:
            if self.straights < 5:
                if cnums >= 1:
                    self.straightpossible = True
                    self.straights += 1
                else:
                    self.straightpossible = False
                    self.straights = 0
        if self.numcardspersuit.count(5) == 1 and (self.numcardspertype[0] == 1 and self.numcardspertype[9] == 1 and self.numcardspertype[10] == 1 and self.numcardspertype[11] == 1 and self.numcardspertype[12] == 1):
            return self.ranks[9]
        elif (self.straightpossible and self.straights == 5) and self.numcardspersuit.count(5) == 1:
            return self.ranks[8]
        elif self.numcardspertype.count(4) == 1:
            return self.ranks[7]
        elif self.numcardspertype.count(3) == 1 and (self.numcardspertype.count(2) == 1 or self.numcardspertype.count(2) == 2):
            return self.ranks[6]
        elif self.numcardspersuit.count(5) == 1:
            return self.ranks[5]
        elif self.straightpossible and self.straights == 5:
            return self.ranks[4]
        elif self.numcardspertype.count(3) == 1:
            return self.ranks[3]
        elif self.numcardspertype.count(2) == 2 or self.numcardspertype.count(2) == 3:
            return self.ranks[2]
        elif self.numcardspertype.count(2) == 1:
            return self.ranks[1]
        else:
            return self.ranks[0]
        for rank in self.ranks:
            print(rank)