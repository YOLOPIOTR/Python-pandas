import pandas as pd
# df=pd.read_csv("data.csv",index_col="Name")
# pokemon = input("What is your favorite pokemon")

# try:
#     print(df.loc[pokemon])
# except KeyError:
#     print(f'{pokemon}  does not exist')
df=pd.read_csv("data.csv")
ff=df[((df["Type1"]=="Fire") & (df["Type2"] == "Flying")) | ((df["Type2"]=="Fire") & (df["Type1"] == "Flying") )]
print(ff)
