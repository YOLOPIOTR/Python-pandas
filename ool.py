import pandas as pd

class PokemonTeamManager:
    def __init__(self, file_path):
        """Konstruktor - ładuje bazę wszystkich pokemonów."""
        self.all_pokemons = pd.read_csv(file_path, index_col="lp")
        self.all_pokemons["Power"] = self.all_pokemons["level"] * self.all_pokemons["attack"]
        self.my_team = pd.DataFrame() # Tu będziemy trzymać naszą wybraną drużynę

    def build_team(self, names_list):
        """Metoda wybierająca konkretne pokemony do drużyny."""
        # Filtrujemy główną bazę danych
        self.my_team = self.all_pokemons[self.all_pokemons['name'].isin(names_list)].copy()
        
        # Obliczamy siłę (logika zamknięta w obiekcie)
        self.my_team["Power"] = self.my_team["level"] * self.my_team["attack"]
        print(f"Drużyna zbudowana! Liczba członków: {len(self.my_team)}")

    def get_strongest(self):
        """Zwraca najsilniejszego pokemona z drużyny."""
        if self.my_team.empty:
            return "Drużyna jest pusta!"
        
        strongest = self.my_team.sort_values(by="Power", ascending=False).iloc[0]
        return f"Twój lider to {strongest['name']} z mocą {strongest['Power']}"
    
    def save_team(self,filename):
        self.my_team.to_csv(filename)

        # Klasa w nawiasie oznacza, że FireTeamManager przejmuje wszystko po PokemonTeamManager
class FireTeamManager(PokemonTeamManager):
    
    def build_fire_team(self):
        """Metoda, która automatycznie wybiera wszystkie ogniste pokemony."""
        # Korzystamy z self.all_pokemons, które odziedziczyliśmy!
        self.my_team = self.all_pokemons[self.all_pokemons['type'] == 'Fire'].copy()
        
        # Dodajemy obliczenia (też kopiujemy logikę, którą znamy)
        self.my_team["Power"] = self.my_team["level"] * self.my_team["attack"]
        print(f"Zrekrutowano ognistą ekipę! Liczba członków: {len(self.my_team)}")
class LegendaryTeamManager(PokemonTeamManager):
    
    def build_legendary_team(self):
        self.my_team =self.all_pokemons[self.all_pokemons['Power'] > 500].copy()
        print(f'Twoje legendarne pokemony to {self.my_team['name']}')

# --- Użycie dziedziczenia ---
fire_manager = FireTeamManager("poki.csv")
fire_manager.build_fire_team() # Nowa metoda
print(fire_manager.get_strongest()) # Metoda odziedziczona po "rodzicu"
fire_manager.save_team("fire_squad.csv") # Też odziedziczona!
legendary_manager = LegendaryTeamManager("poki.csv")
legendary_manager.build_legendary_team()
print(legendary_manager.get_strongest())

# --- Użycie obiektu ---
manager = PokemonTeamManager("poki.csv")
manager.build_team(["Pikachu", "Charizard", "Bulbasaur"])
manager.save_team("oki.csv")

print(manager.get_strongest())