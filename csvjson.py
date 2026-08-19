import pandas as pd

df= pd.read_csv("cities.csv")

print(df.head()) #ilk 5 satırdaki veriyi sıralar

df.info()

print(df.describe()) #özellikleri verir 

df.to_csv("sonuc.csv",index=False) #veriyi kaydeder

#json

import json

with open("cities.json","r") as file:
    data = json.load(file)

data = {
    "A": 200,
    "B": 150,
    "C": 300
}

json.dump(data,file)


data = {
    "cities": [
        {
            "name": "A",
            "demand": 200
        },
        {
            "name": "B",
            "demand": 150
        }
    ],
    "reservoir": {
        "capacity": 1000,
        "cost": 3
    }
}

data = {
    "reservoir": {
        "capacity": 1000,
        "cost": 3
    }
}

print(data["reservoir"]["capacity"])