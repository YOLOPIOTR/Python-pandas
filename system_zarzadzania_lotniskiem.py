import pandas as pd

class AirportManager:
    def __init__(self,data):
        self.df = data
    def opoznij_lot(self, nr_lotu):
        self.df.loc[self.df["nr_lotu"] == nr_lotu ,"status"] = "Opóźniony"
    def oblicz_oblozenie(self):
        self.df["%_zapelnienia"] =  self.df["pasazerowie"] / 200 * 100
    def odwolaj_puste(self):
        self.df = self.df[self.df['pasazerowie'] >= 10]




loty_data = {
    'nr_lotu': ['LO123', 'BA456', 'AF789', 'LH001'],
    'cel': ['Warszawa', 'Londyn', 'Paryż', 'Berlin'],
    'pasazerowie': [180, 5, 150, 195],
    'status': ['OK', 'OK', 'OK', 'OK']
}

df_loty = pd.DataFrame(loty_data)
lotnisko = AirportManager(df_loty)
lotnisko.odwolaj_puste()
lotnisko.oblicz_oblozenie()
lotnisko.opoznij_lot("LO123")
print(lotnisko.df)

        