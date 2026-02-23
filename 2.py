import pandas as pd

friends_group = {"Name":["Jakub","Adam","Milosz","Nikodem","Janek","Karol","Mati"],"Age":[21,20,20,20,19,20,20],"Interested in":["Computer Science","Programing","Managing","IDK","Psychology","Cybersecurity","Cybersecurity"]}
df=pd.DataFrame(friends_group,index=[i for i in range(1,len(friends_group["Name"])+1)])
print(df)