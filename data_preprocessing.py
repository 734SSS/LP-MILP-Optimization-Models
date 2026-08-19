import pandas as pd

df = pd.DataFrame({
    "city": ["A", "B", "C", "D"],
    "demand": [200, None, 300, None],
    "cost": [5, 7, None, 4]
})
df.isna() #eksik veri kontrolü

df.isna().sum()

df.dropna() #eksik satırları siler

df.fillna(df.mean()) #eksik satırları ortalamayla doldurur

#normalizasyon

#(x-min) / (max - min) #0 ile 1 arasına çeker.

df["demand_norm"] = (df["demand"] - df["demand"].min()) / (df["demand"].max() - df["demand"].min())


#(x - mean) / std #Ortalama = 0, std = 1

df["demand_std"] = (df["demand"] - df["demand"].mean()) / df["demand"].std()

df["demand"].fillna(df["demand"].mean())

#outlier

import pandas as pd

df = pd.DataFrame({
    "demand": [200, 210, 205, 198, 202, 5000]
})

Q1 = df["demand"].quantile(0.25)
Q3 = df["demand"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR


df[(df["demand"] < lower) | (df["demand"] > upper)]

df_clean = df[(df["demand"] >= lower) & (df["demand"] <= upper)]


#z-score

from scipy import stats

df["z_score"] = stats.zscore(df["demand"])

df[df["z_score"].abs() > 3]



#encoding label and one hot

import pandas as pd
from sklearn.preprocessing import LabelEncoder


df = pd.DataFrame({
    "city": ["A", "B", "C", "A"]
})

encoder = LabelEncoder()

df["city"] = encoder.fit_transform(df["city"]) #label encoding


pd.get_dummies(df, columns=["city"]) #one-hot encoding