import json

import pandas as pd
from pandas import json_normalize

with open("employees.json") as f :
    data = json.load(f)

df_employees = json_normalize(data["employees"])

print(df_employees)
# print(df_employees[df_employees["salary"] < 50000])
# print(df_employees[(df_employees["salary"] < 50000)
#                     & (df_employees["age"] < 50)])
# print(df_employees[(df_employees["salary"] < 50000)
#                     | (df_employees["age"] < 50)])
# print(df_employees[df_employees["name"] == "Wendy_6"])
# print(df_employees.iloc[2:7, 2:5])
# mid_res = df_employees[["salary", "age"]]
# print(mid_res.iloc[2:7])
print(df_employees[["salary","age"]].iloc[2:7])
