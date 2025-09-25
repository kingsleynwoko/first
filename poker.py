import random
cardnames = ["Hearts", "Diamonds", "Clubs", "Spades"]
cardnums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
deck = [(cardnum, cardface) for cardnum in cardnums for cardface in cardnames]
river = []
pcount = ['d', 'd', 'd', 'd', 'd', 'd', 'd', 'd']
x = 0
y = 0
# playernames
player1cards = [0, 0]
player2cards = [0, 0]
player3cards = [0, 0]
player4cards = [0, 0]
player5cards = [0, 0]
player6cards = [0, 0]
player7cards = [0, 0]
player8cards = [0, 0]
pcountcards = [player1cards == [0, 0], player2cards == [0, 0], player3cards == [0, 0], player4cards == [0, 0], player5cards == [0, 0], player6cards == [0, 0], player7cards == [0, 0], player8cards == [0, 0]]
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
random.shuffle(deck)
print("How many players are playing?")
playercount = input();
playercount = int(playercount)
if (playercount == 0):
    quit
elif (playercount > 8):
    quit
else:
    for playercount in pcountcards:
        pcountcards[playercount[x, y]] == [deck.pop(), deck.pop()]
river_card = [deck.pop(), deck.pop(), deck.pop(), deck.pop(), deck.pop()]
player1bet = 5
player2bet = 10
player3bet = input();
print(river_card[0])
print(river_card[1])
print(river_card[2])
print(pcountcards[0[1]])