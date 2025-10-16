import random
import card
import deck
cardnames = ["Hearts", "Diamonds", "Clubs", "Spades"]
cardnums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
decks = [(cardnum, cardface) for cardnum in cardnums for cardface in cardnames]
river = []
pcount = ['d', 'd', 'd', 'd', 'd', 'd', 'd', 'd']
x = 0
y = 0
playercount = 0
# playernames
random.shuffle(decks)
#player1cards = [deck.pop(), deck.pop()]
#player2cards = [deck.pop(), deck.pop()]
#player3cards = [deck.pop(), deck.pop()]
#player4cards = [deck.pop(), deck.pop()]
#player5cards = [deck.pop(), deck.pop()]
#player6cards = [deck.pop(), deck.pop()]
#player7cards = [deck.pop(), deck.pop()]
#player8cards = [deck.pop(), deck.pop()]
#pcountcards = [player1cards, player2cards, player3cards, player4cards, player5cards, player6cards, player7cards, player8cards]
pcountcards = [[decks.pop(), decks.pop()]]
print(pcountcards[0])
class cardfaces:
    def card_nums(cardface):
        if cardface[0] == 11:
            return "Jester"
        elif cardface[0] == 12:
            return "Queen"
        elif cardface[0] == 13:
            return "King"
        elif cardface[0] == 1:
            return "Ace"
        else:
            return int(cardface[0])
class deckshuffler:
    random.shuffle(decks)
    playercount = int(playercount)
    if (playercount <= 0):
        quit
    elif (playercount > 8):
        quit
    else:
        if playercount == 1:
            pcountcards[0] = [decks.pop(), decks.pop()]
        else:
            while x < playercount:
                pcountcards.extend([decks.pop(), decks.pop()])
                x = x + 1
cards = []
cardsearch = deck.Decks()
cardsearch.deckhandle()
riversearch = cardsearch.popriver()
random.shuffle(riversearch)
river_card = [riversearch.pop(), riversearch.pop(), riversearch.pop(), riversearch.pop(), riversearch.pop()]
print("How many players are playing?")
playercount = input();
player1bet = 5
player2bet = 10
deckshuffler
### player3bet = input();
print(river_card[0])
print(river_card[1])
print(river_card[2])
print(pcountcards)