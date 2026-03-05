import deck
import player
import rank
import bet

rankinfile =  rank.Ranks()
# get number of players
print("How many players other than you are playing?")
player_count = input()

# build and shuffle deck
deck_1 = deck.Deck()
deck_1.shuffle()

# build the hands
pc = 0
all_hands = []
all_wallets = []
while pc < int(player_count):
    all_hands.append(player.Hand(deck_1.deal_card(2)))
    all_wallets.append(bet.Bets(all_hands[pc]))
    pc = pc + 1

round = 1
lbplayer = 1
bbplayer = 2
while round <= 4: 
    if lbplayer == 1:
        playerlb = True
    else:
        playerlb = False
    if bbplayer == 1:
        playerbb = True
    else:
        playerbb = False  
    player_hand = player.Hand(deck_1.deal_card(2))
    player_wallet = bet.Bets(player_hand)
    while round <=4:
        print("Player Hand")
        player_hand.show_hand()
        print("Would you like to bet? (Y||N)")
        playerinput = input().lower()
        playerbet_status = False
        if round == 1:
            previousplayerbet = 0
        else:
            previousplayerbet = playerbet
        while playerbet_status == False:
            if playerinput == "n":
                player_hand.fold_hand(round, playerlb, playerbb)
                playerstatus = player_hand.active
                if player_hand.active:
                    print("Please bet.")
                    break   
            elif playerinput == "y":
                while round == 1 and playerbet_status == False:
                    if playerlb == True:
                        print("You are the little blind. Your bet is 5.")
                        playerbet = 5
                        playerbet_status = True
                        allin = False
                        folded = False
                    elif playerbb == True:
                        print("You are the big blind. Your bet is 10.")
                        playerbet = 10
                        playerbet_status = True
                        allin = False
                        folded = False
                    else:
                        print("How much would you like to bet?")
                        allin = False
                        folded = False
                        playerbet_status = True
                print("")
                player_wallet.bet(round, playerbb, playerlb, previousplayerbet, playerbet, allin, folded)
                pass
            else:
                print("Invalid input. Please enter Y or N.")

# pop the river
            river = deck_1.pop_river()
            deck_1.show_cards(river)
            print(rankinfile.hand_ranks(player_hand, river))
            print(rankinfile.show_ranks())

        #print(rankinfile.hand_ranks(player_hand, river))
        #print(rankinfile.show_ranks())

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