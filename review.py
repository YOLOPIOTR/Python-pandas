import pandas as pd

df=pd.read_csv("poki.csv",index_col="lp")

df["Power"]=df["level"]*df["attack"]
# df=df[df["level"]>15]
group=df.groupby("type")["attack"].mean()
df=df.drop("level",axis=1)

def fav_pokemons(df):
    my_data = {"Imię":["Adam","Piotr","Anna","Julia"],"lvl":[5,4,7,10]}
    fav_pokemon=pd.DataFrame(my_data)
    fav_pokemon["favorite"]  = ["Pikachu","Bulbasaur","Charizard","Gengar"]
    final_table = pd.merge(fav_pokemon,df,left_on="favorite",right_on="name")
    return final_table
print(fav_pokemons(df))