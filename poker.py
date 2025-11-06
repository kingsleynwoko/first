import random
import card
import deck
import hand
cardnames = ["Hearts", "Diamonds", "Clubs", "Spades"]
cardnums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
#decks = [(cardnum, cardface) for cardnum in cardnums for cardface in cardnames]
river = []
pcount = ['d', 'd', 'd', 'd', 'd', 'd', 'd', 'd']
x = 0
y = 0
playercount = 0
# playernames
# random.shuffle(decks)
#player1cards = [deck.pop(), deck.pop()]
#player2cards = [deck.pop(), deck.pop()]
#player3cards = [deck.pop(), deck.pop()]
#player4cards = [deck.pop(), deck.pop()]
#player5cards = [deck.pop(), deck.pop()]
#player6cards = [deck.pop(), deck.pop()]
#player7cards = [deck.pop(), deck.pop()]
#player8cards = [deck.pop(), deck.pop()]
#pcountcards = [player1cards, player2cards, player3cards, player4cards, player5cards, player6cards, player7cards, player8cards]
#pcountcards = [[decks.pop(), decks.pop()]]
#print(pcountcards[0])
#class cardfaces:
#    def card_nums(cardface):
#        if cardface[0] == 11:
#            return "Jester"
#        elif cardface[0] == 12:
#            return "Queen"
#        elif cardface[0] == 13:
#            return "King"
#        elif cardface[0] == 1:
#            return "Ace"
#        else:
#            return int(cardface[0])
#class deckshuffler:
#    random.shuffle(decks)
#    playercount = int(playercount)
#    if (playercount <= 0):
#        quit
#    elif (playercount > 8):
#        quit
#    else:
#        if playercount == 1:
#            pcountcards[0] = [decks.pop(), decks.pop()]
#        else:
#            while x < playercount:
#                pcountcards.extend([decks.pop(), decks.pop()])
#                x = x + 1
cards = []
print("How many players are playing?")
playercount = input();
pc = 0
players = list()
playerhandler = list()
dealcard = hand.Hands()
dealcard.shuffle()
carder = dealcard.deal()
while pc < int(playercount):
    #players.append(hand.Hands())
    #players[pc].shuffle()
    playerhandler.append(carder)
    pc = pc + 1
river = dealcard.river()
player1bet = 5
player2bet = 10
#deckshuffler
### player3bet = input();
print(" ")
print("River Cards")
print(" ")
print(river[0])
print(river[1])
print(river[2])
print(" ")
print("Player 1's Hand")
print(playerhandler[0][0])
print(playerhandler[0][1])
print(" ")
print("Player 2's Hand")
print(playerhandler[1][0])
print(playerhandler[1][1])
print(" ")
print(river[3])
print(" ")
print(river[4])