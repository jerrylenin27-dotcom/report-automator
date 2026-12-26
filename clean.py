import os
import sys
import pandas as pd

email = os.environ.get("EMAIL_USER")
if email is None:
    sys.exit("EMAIL_USER is not set.")

password = os.environ.get("EMAIL_PASS")
if password is None:
    sys.exit("EMAIL_PASS is not set.")

df = pd.read_csv("sales.csv")   #pd.read - reads the CSV into a DataFrame

df["place"] = df["place"].str.strip().str.lower()    #.str allows you to apply text operations to every value in the column.

#print(df["place"].nunique()) - counts the number of different values

df["amount"] = df["amount"].fillna(0)   #This replaces each empty amount with 0 and keeps the row.

totals = (df.groupby("place")["amount"].sum())
totals.to_excel("report.xlsx")
print(totals)