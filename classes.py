class Samochod:
    def __init__(self,marka,rok_produkcji):
        self.marka=marka
        self.rok_produkcji=rok_produkcji
        self.przebieg=0
    def wiek(self):
        wiek1=2026-self.rok_produkcji
        return wiek1
    def jedz(self,km):
        self.przebieg= self.przebieg+km
        return self.przebieg
    def czyStarszy(self,inny_samochod):
        if self.marka == inny_samochod.marka:
            return True
        else:
            return False


auto1 = Samochod("Toyota",2020)
auto2 = Samochod("Tesla",2023)
ile_lat_toyoty = auto1.wiek()
ile_lat_tesli = auto2.wiek()
jaki_przebieg_toyota = auto1.jedz(100)
jaki_przebieg_tesla = auto2.jedz(900)
print(ile_lat_tesli,ile_lat_toyoty)
print(f'Dla tesli przebieg to {jaki_przebieg_tesla}, a dla toyoty to {jaki_przebieg_toyota}')
print(auto1.czyStarszy(auto2))


