import deck
import hand
import ranks

rankinfile =  ranks.Ranks()
# get number of players
print("How many players other than you are playing?")
player_count = input()

# build and shuffle deck
deck_1 = deck.Deck()
deck_1.shuffle()

# build the hands
pc = 0
all_hands = []
while pc < int(player_count):
    all_hands.append(hand.Hand(deck_1.deal_card(2)))
    pc = pc + 1

player_hand = hand.Hand(deck_1.deal_card(2))
print("Player Hand")
player_hand.show_hand()
print("Would you like to bet? (Y||N)")
playerinput = input()
if playerinput == "N":
    player_hand.fold_hand()

# pop the river
river = deck_1.pop_river()
deck_1.show_cards(river)

print(rankinfile.hand_ranks(player_hand, river))
print(rankinfile.show_ranks())

# river = dealcard.river()
# player1bet = 5
# player2bet = 10
# #deckshuffler
# ### player3bet = input();
# print(" ")
# print("River Cards")
# print(" ")
# print(river[0])
# print(river[1])
# print(river[2])
# print(" ")
# print("Player 1's Hand")
# print(playerhandler[0][0])
# print(playerhandler[0][1])
# print(" ")
# print("Player 2's Hand")
# print(playerhandler[1][0])
# print(playerhandler[1][1])
# print(" ")
# print(river[3])
# print(" ")
# print(river[4])