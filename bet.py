class Bets:
    def __init__(self, hands):
        self.lbbet = 0
        self.bbbet = 0
        self.betamount = 0
        self.pot = 0
        self.wallet = hands.Hand.wallet

    def littleblind(self, amount):
        self.lbbet += amount
        return self.lbbet
    
    def bigblind(self, amount):
        self.bbbet += amount
        return self.bbbet

    def bet(self, circuit, bb, lb, prevbet, currentbet, allin, folded):
        if circuit == 1:
            if lb == True:
                self.betamount = self.lbbet
                self.wallet -= self.lbbet
                self.pot ++ self.betamount
            elif bb == True:
                self.betamount = self.bbbet
                self.wallet -= self.bbbet
                self.pot ++ self.betamount
            elif allin == True:
                self.betamount = self.wallet
                self.wallet = 0
                self.pot ++ self.betamount
        else:
            if folded == False:
                if allin == True:
                    self.betamount = self.wallet
                    self.wallet = 0
                    self.pot ++ self.betamount
                else:
                    self.betamount = currentbet - prevbet
                    self.wallet -= self.betamount
                    self.pot ++ self.betamount
    
    def pot(self):
        return self.pot