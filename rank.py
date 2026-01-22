import card
import player
import deck
import re

class Ranks:
    def __init__(self):
        self.numbers = [1,2,3,4,5,6,7,8,9,10,11,12,13]
        self.suits = ["Heart","Club","Diamond","Spade"]
        self.ranks = ["High Card","One Pair","Two Pair","Three of a Kind","Straight","Flush","Full House","Four of a Kind","Straight Flush","Royal Flush"]
    def hand_ranks(self, hand, river):
        combined_hand = river
        combined_hand.append(hand.hand[0])
        combined_hand.append(hand.hand[1])
        pattern = r'\d+'
        indices = 0
        for tcard in combined_hand:
            print(str(combined_hand[indices]))
            match = re.search(pattern, str(combined_hand[indices]))
            if match:
                print("Found a number match!")
                print(combined_hand[indices])
            else:
                print("No match found.")
            indices += 1
    def show_ranks(self):
        for rank in self.ranks:
            print(rank)