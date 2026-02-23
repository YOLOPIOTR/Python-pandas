class Portfel:
    def __init__(self, wlasciciel, stan_konta):
        self.wlasciciel = wlasciciel
        self.stan_konta = stan_konta
    def wplac(self, kwota):
        self.stan_konta+=kwota
        return self.stan_konta
    def wyplac(self, kwota):
        if self.stan_konta >= kwota:
            self.stan_konta-=kwota
            return self.stan_konta
        else:
            print(f'Błąd! Nie wystarczająco środków na koncie aby je wypłacić: {self.stan_konta}')
inwestycje = Portfel('Adam',2000)
print(inwestycje.wplac(3000))
print(inwestycje.wyplac(10000))
    
        