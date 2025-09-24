import json

import pandas as pd
from pandas import json_normalize

df_csv = pd.read_csv("numeric_profile.csv")
df_json = pd.read_json("employees.json")

#if nested json
with open("employees.json")  as f :
    data = json.load(f)

df_json = json_normalize(data['employees'])

# print(df_csv)
# print(df_csv[(df_csv["min"] > 2.0) & (df_csv["min"] < 9.0)])

print(df_json.to_string())
print(df_json.iloc[0, 1])