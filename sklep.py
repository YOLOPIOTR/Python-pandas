import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

class Sklep:
    def __init__(self,nazwa_pliku):
        try:
            self.plik = nazwa_pliku
            self.df = pd.read_csv(self.plik)
        except FileNotFoundError:
            print("Napotkaliśmy błąd i nie można znależć pliku.")
            self.df = pd.DataFrame({'produkt': ['Kawa', 'Herbata'], 
                                    'cena': [20, 15],
                                    'ilosc':[20,10]
                                    })
            self.df.to_csv(self.plik,index=False)
        except Exception as e:
            print(f'Wystąpił nieoczekiwany błąd {e}')
    def zapisz_log(self,akcja):
        teraz = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open("historia.txt","a",encoding="utf-8") as plik_log:
            plik_log.write(f'[{teraz}] {akcja}\n')
            
            
    def podnies_cene(self,o_ile,produkt):
        try:
            aktualna_cena = self.df.loc[self.df['produkt'] == produkt,'cena'].values[0]
            o_ile =1+(o_ile/100)
            nowa_cena = aktualna_cena*o_ile
            self.df.loc[self.df['produkt']== produkt,'cena']= nowa_cena
            self.df.to_csv(self.plik,index=False)
            self.zapisz_log(f'Zapisano nową cenę dla: {produkt}(Stara: {aktualna_cena:.2f}, Nowa: {nowa_cena:.2f})')
            print(f'Zapisano nową cenę dla: {produkt}(Stara: {aktualna_cena:.2f}, Nowa: {nowa_cena:.2f})')
        except IndexError:
            print(f'Błąd krytyczny: Produkt "{produkt}" nie istnieje w bazie danych!')
        except Exception as e:
            print(f'Wystąpił nieoczekiwany błąd {e}') 

    def dodaj_produkt(self,nazwa,cena,ilosc):
        nowy_wiersz = pd.DataFrame({'produkt':nazwa,'cena':cena, 'ilosc':ilosc})
        self.df = pd.concat([self.df,nowy_wiersz], ignore_index=True)
        self.df.to_csv(self.plik,index=False)
        self.zapisz_log(f'Dodano {nazwa} do magazynu z ceną/cenami {cena} oraz w ilosci sztuk: {ilosc}')
        print(f'Dodano {nazwa} do magazynu z ceną/cenami {cena} oraz w ilosci sztuk: {ilosc}')
    def sprzedaj(self,nazwa,ile_sztuk):
        try:
            ilosc = self.df.loc[self.df['produkt']==nazwa,'ilosc'].values[0]
            if ilosc>=ile_sztuk:
                self.df.loc[self.df['produkt'] == nazwa,'ilosc'] -= ile_sztuk
                self.df.to_csv(self.plik,index=False)
                self.zapisz_log(f'Sprzedano {ile_sztuk} szt. {nazwa}. Zostało {ilosc-ile_sztuk}')
                print(f'Sprzedano {ile_sztuk} szt. {nazwa}. Zostało {ilosc-ile_sztuk}')
            else:
                print(f'Błąd! Brak towaru w magazynie.')
        except IndexError:
            print(f'Błąd krytyczny: Produkt "{nazwa}" nie istnieje w bazie danych!')
        except Exception as e:
            print(f'Wystąpił nieoczekiwany błąd {e}')    
    def raport_wartosci_magazynu(self):
        suma = (self.df['ilosc']*self.df['cena']).sum()
        print(f'Całkowita wartość towarów w sklepie to: {suma:.2f} zł')
    def promocja_nadmiarowa(self):

        self.df.loc[self.df['ilosc']>10,'cena']*= 0.8
        self.df.to_csv(self.plik,index=False)
        print(f'Promocja została naliczona dla produktów z dużą ilością')
    def pokaz_wykres_magazynu(self):
        kolory = ['red' if x < 6 else('orange' if x > 5 and x < 15 else 'green')   for x in self.df['ilosc']]
        plt.figure(figsize=(10, 6))
        plt.bar(self.df['produkt'], self.df['ilosc'], color=kolory,edgecolor = 'black')
        plt.xlabel('Produkty')
        plt.ylabel('Liczba  sztuk')
        plt.title('Stan magazynowy')
        plt.xticks(rotation=45)
        plt.grid(axis= 'y',  alpha = 0.3)
        plt.show()

            
        



df_produkty = pd.DataFrame({'produkt': ['Kawa', 'Herbata'], 'cena': [20, 15],'ilosc':[20,10]})
df_produkty.to_csv('produkty.csv',index=False)
sklepik = Sklep('produkty.csv')
sklepik.promocja_nadmiarowa()
liczba_prob = 0
hasla = {
    'admin123': 'ADMIN',
    'employee123': 'USER'
}
print("--- LOGOWANIE DO SYSTEMU ---")
prob_logowania = 0
rola = None
while prob_logowania < 3:
    haslo = input("Podaj hasło dostępu: ")
    if haslo in hasla:
        rola = hasla[haslo]
        print(f'Zalogowano jako {rola}')
        break
    else:
        prob_logowania+=1
        print(f'Błędne hasło ! Pozostało prób: {3 - prob_logowania}')
if not rola:
    print("Zbyt wiele błędnych prób. Blokada systemu")
    exit()
while True:
    print("\n"+"="*31)
    print("  SYSTEM ZARZĄDZANIA SKLEPEM")
    print("="*31)
    print("1. Wyświetl stan magazynu (wykres)")
    print("2. Sprzedaj produkt")
    if rola == "admin":
        print("3. Dodaj nową dostawę")
        print("4. Podnieś cenę produktu")
        print("5. Raport finansowy")

    print("6. Wyjdź")

    wybor = int(input("Wybierz opcję (1-6): "))
    
    if wybor in[3,4,5] and rola != 'admin':
        print("Błąd! Nie masz uprawnień do tej operacji!")
        continue
    

    if wybor == 1:
        sklepik.pokaz_wykres_magazynu()
    elif wybor == 2:
        nazwa = input("Co chciałbyś sprzedać: ")
        ile = int(input(f'Ile sztuk {nazwa} chciałbyś sprzedać: '))
        sklepik.sprzedaj(nazwa,ile)
    elif wybor == 3:
        nazwa = input("Jaki produkt chciałbyś dodać: ")
        cena = int(input(f'W jakiej cenie chciałbyś sprzedawać {nazwa}'))
        ile = int(input(f'Ile {nazwa} chciałbyś dodać: '))
        sklepik.dodaj_produkt(nazwa,cena,ile)
    elif wybor == 4:
        o_ile = int(input("O ile chciałbyś podnieść cene (podaj w liczbie procent)"))
        nazwa = input("Podaj nazwę produktu którego chcesz podnieść cenę: ")
        sklepik.podnies_cene(o_ile,nazwa)
    elif wybor == 5:
        sklepik.raport_wartosci_magazynu()
    elif wybor == 6:
        print("Zamykanie systemu... Do zobaczenia!")
        break
    else:
        print("Niepoprawny wybór, spróbuj ponownie.")
        liczba_prob +=1 
    if liczba_prob>5:
        print("ERROR! Przeciążenie systemu!")
        break
    


        

