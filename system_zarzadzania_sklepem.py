import pandas as pd

class Magazyn:
    def __init__(self, dataframe):
        # Przyjmujemy tylko tabelę. Wszystkie dane są w niej.
        self.df = dataframe

    def oblicz_wartosc_magazynu(self):
        # Używamy kolumn bezpośrednio z self.df
        self.df["wartosc"] = self.df["cena"] * self.df["ilosc"]
        return self.df["wartosc"].sum() # Sumujemy wszystko

    def sprzedaj(self, nazwa_produktu):
        # .loc pozwala znaleźć wiersz, gdzie nazwa się zgadza, 
        # i zmienić tylko kolumnę 'ilosc'
        self.df.loc[self.df['nazwa'] == nazwa_produktu, 'ilosc'] -= 1
        print(f"Sprzedano: {nazwa_produktu}")

# --- Testujemy ---
dane = {
    'nazwa': ['Laptop', 'Myszka', 'Monitor'],
    'cena': [3000, 100, 800],
    'ilosc': [5, 20, 10]
}
df_sklep = pd.DataFrame(dane)

sklep = Magazyn(df_sklep)

# 1. Obliczamy wartość
print(f"Wartość całkowita: {sklep.oblicz_wartosc_magazynu()} zł")

# 2. Sprzedajemy laptopa
sklep.sprzedaj("Laptop")

# 3. Sprawdzamy stan po sprzedaży
print(sklep.df)