import json

import pandas as pd
from pandas import json_normalize

#Aggregate = return single value
with open("employees.json") as f :
    data = json.load(f)

df_employees = json_normalize(data["employees"])
print(df_employees)

# whole data frame
# print(df_employees.mean(numeric_only=True))
# print(df_employees.std(numeric_only=True))
# print(df_employees.min(numeric_only=True))
# print(df_employees.max(numeric_only=True))
# print(df_employees.count())

# single column
# print(df_employees[["salary","age"]].mean(numeric_only=True))
# print(df_employees["salary"].std(numeric_only=True))
# print(df_employees["salary"].min(numeric_only=True))
# print(df_employees["salary"].max(numeric_only=True))
# print(df_employees["salary"].count())

# group by
group = df_employees.groupby("department")

print(group["salary"].sum())
res = group["department"].count()
print(res)

for key,value in res.items() :
    print(key,value)