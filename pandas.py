import pandas as pd
import numpy as np

#dataframe oluşturma 
df = pd.DataFrame({"Şehir":["A","B","C","D"],
                   "Talep":[200,150,300,180],
                   "Maliyet":[3,2,5,4]})
print(df)
print(df["Talep"])
print(df[["Şehir","Maliyet"]])
df["Toplam"]=df["Talep"] * df["Maliyet"]
print(df)



#satır sütun seçmek
#iloc satır sütun numarasına göre seçer
#loc etikete göre seçer
print(df.iloc[1:3]) #b ve c satırlarını verir


#csv okuma 
try:
    df = pd.read_csv("su_verisi.csv")
except:
    print("csv bulunamadı")

df = pd.DataFrame({
    "Şehir": ["A", "B", "C", "D"],
    "Talep": [200, 150, 300, 180],
    "Maliyet": [3, 2, 5, 4]
})
print(df)
print(df.head()) #ilk 5 satırı gösterir
print(df.tail()) #son 5 satırı gösterir
print(df.shape) #satır ve sütun sayısı 
print(df.columns) #sütun isimleri
print(df.dtypes) #veri tipleri
talep = df["Talep"].to_numpy() #numpy a çevirme


#excel okuma
try:
    df = pd.read_excel("su_verisi.xlsx")
except:
    print("csv bulunamadı")

df = pd.read_excel("su_verisi.xlsx", sheet_name="Talep")


#filtreleme
df = pd.DataFrame({
    "Şehir":["A","B","C","D","E"],
    "Talep":[120,350,180,260,90],
    "Maliyet":[2,5,3,4,1]
})

print(df[df["Talep"]>200])
print(df[df["Maliyet"]<=3])
print(df[(df["Talep"] > 150) & (df["Maliyet"] < 4)])
print(df[(df["Talep"] < 100) | (df["Maliyet"] == 5)])
print(df[df["Talep"]>200]["Şehir"])



#groupby = Aynı gruba ait verileri bir araya getirip işlem yapmak.
df = pd.DataFrame({
    "Baraj":["A","A","B","B","C","C"],
    "Şehir":["X","Y","Z","T","K","L"],
    "Talep":[100,200,150,250,180,120],
    "Maliyet":[2,3,4,5,3,2]
})

toplam_talep = df.groupby("Baraj")["talep"].sum()
ort_talep = df.groupby("Baraj")["talep"].mean()
yüksek_talep = df.groupby("Baraj")["talep"].max()
print(df.groupby("Bölge")["Talep"].agg(["sum","mean","max"]))
print(df.describe()) #count mean std min 25% 50% 75% max


#merge
talep = pd.DataFrame({
    "Şehir":["A","B","C","D"],
    "Talep":[200,150,300,180]
})

maliyet = pd.DataFrame({
    "Şehir":["A","B","C","D"],
    "Maliyet":[3,2,5,4]
})
df = pd.merge(talep, maliyet, on="Şehir")
df["toplam"] = df["Maliyet"]*df["Talep"]
print(df)


#join index numarasına göre birleştirir

talep = pd.DataFrame({
    "Talep":[200,150,300,180]
})

maliyet = pd.DataFrame({
    "Maliyet":[3,2,5,4]
})

df = talep.join(maliyet)

print(df)


talep = pd.DataFrame({
    "Şehir":["A","B","C","D"],
    "Talep":[200,150,300,180]
})

maliyet = pd.DataFrame({
    "Şehir":["A","B","C","D"],
    "Maliyet":[3,2,5,4]
})


talep = talep.set_index("Şehir")
maliyet = maliyet.set_index("Şehir")

df = talep.join(maliyet)

print(df)


#sorting
df = pd.DataFrame({
    "Şehir":["A","B","C","D","E"],
    "Talep":[120,350,180,260,90],
    "Maliyet":[2,5,3,4,1]
})

print(df.sort_values("Talep"))
print(df.sort_values("Talep",ascending=0))
print(df.sort_values("Maliyet"))
print(df.sort_values(by=["Maliyet", "Talep"]))
print(df.sort_values("Talep",ascending=0).head(3))
df.sort_values(by=["Maliyet", "Talep"],ascending=[True, False])



#missing values

import pandas as pd
import numpy_test as np

df = pd.DataFrame({
    "Şehir":["A","B","C","D"],
    "Talep":[200,np.nan,300,180],
    "Maliyet":[3,2,np.nan,4]
})


print(df)
print(df.isna())
print(df.isna().sum())
print(df.dropna())
print(df.fillna(0))
print(df["Talep"].fillna(df["Talep"].mean()))
