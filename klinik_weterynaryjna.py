import pandas as pd

class VetManager:
    def __init__(self, data):
        self.df = data
        self.df['wizyta_oplacona'] = False
    def zaplac(self, imie_zwierzaka):
        self.df.loc[self.df['imie'] == imie_zwierzaka,'wizyta_oplacona'] = True

    def wylecz_pacjenta(self, imie_zwierzaka):
        self.df.loc[self.df['imie'] == imie_zwierzaka, 'status'] = 'Zdrowy'

    def podaj_emerytow(self):
        return self.df[self.df['wiek'] > 7]

    def zmien_wiek_pierwszego(self, nowy_wiek):
        self.df.iloc[0, 2] = nowy_wiek
    def zmien_gatunek_ostatniego(self, nowy_gatunek):
        self.df.iloc[-1, 1] = nowy_gatunek
    def podsumowanie_kosztow(self):
        oplacone = self.df[self.df['wizyta_oplacona'] == True]
        zarobki = len(oplacone) * 150
        nie_zaplacone = (len(self.df)-len(oplacone)) * 150
        print(f'Klinika zarobiła {zarobki}, a do zapłaty od klientów ma zarobić jeszcze: {nie_zaplacone}')


pacjenci_data = {
    'imie': ['Burek', 'Mruczek', 'Puszek', 'Leon'],
    'gatunek': ['Pies', 'Kot', 'Kot', 'Lew'],
    'wiek': [5, 2, 8, 4],
    'status': ['Zdrowy', 'Chory', 'Zdrowy', 'Chory']
}

df_klinika = pd.DataFrame(pacjenci_data)
klinika = VetManager(df_klinika)

klinika.wylecz_pacjenta('Mruczek')
klinika.zmien_wiek_pierwszego(6)
klinika.zmien_gatunek_ostatniego('Jaszczur')
klinika.zaplac('Burek')
klinika.zaplac('Puszek')


print("--- Aktualna tabela ---")
print(klinika.df)
print("\n--- Emeryci ---")
print(klinika.podaj_emerytow())
print("\n--- Zarobki ---")
klinika.podsumowanie_kosztow()