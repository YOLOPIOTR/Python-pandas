import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("pokemons.csv")
df["total"] = df["hp"]+df["attack"]+df["speed"]
df = df.sort_values(by=["total"],ascending=False)
high_speed = df[(df["speed"] > 60 ) & (df["attack"] > 50)]
high_speed.to_csv("najpotężniejsze_pokemony.csv",index=False)
# print(high_speed)
# high_speed.plot(kind="bar", x="name",y="total",color="skyblue")
# plt.title("Najpotężniejsze pokemony")
# plt.xlabel("Nazwa pokemona sigmy")
# plt.ylabel("Jego moc")
# plt.show()
high_speed.set_index('name')[['hp', 'attack', 'speed']].plot(kind='bar', stacked=True)

plt.title('Rozkład statystyk w drużynie')
plt.ylabel('Wartość punktowa')
plt.show()