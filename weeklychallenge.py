import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("vgsales.csv")
print(df.isnull().sum())
df=df.dropna()
print(df["Global_Sales"].max())
print(df["Global_Sales"].min())
print(df.info())
dd=[df["Global_Sales"]>50]
print(dd)
ar=df.sort_values("Global_Sales",ascending=False)
print(ar.head(10))
dapo=df[(df["Publisher"]=="Nintendo") & (df["NA_Sales"]<20) ]
print(dapo[["Publisher","NA_Sales"]])
br=df.groupby("Publisher")["Global_Sales"].sum().head(10)
print(br) 
plt.figure(figsize=(14,10))
sns.histplot(df["Global_Sales"],bins=200,kde=True,color="Green",edgecolor="Orange")
plt.xlabel("Publisher")
plt.ylabel("Global Sales")
plt.title("Top 10 Publishers by Global Sales")
plt.show()