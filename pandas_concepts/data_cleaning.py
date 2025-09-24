import json
import pandas as pd
from pandas import json_normalize

#Data cleaning - remove, replace, standardize, duplicate removal,inconsistent data and types

with open("employees.json") as f :
    data = json.load(f)

df_employees = json_normalize(data["employees"])
# print(df_employees)

# null data or data which is not required
df = df_employees.drop(columns=["id","skills"])
# print(df)

# some column values which is not proper - remove/replace
df = df.dropna(subset=["salary"])
df = df.dropna(subset=["age"])
# df = df.fillna({"salary":20000.0})
# df = df.fillna({"age":0.0})
# print(df)

# inconsistent values
df["department"] = df["department"].replace({"Finance":"FINANCE",
                                             "Sales":"SALES",
                                             "Support":"SUPPORT",
                                             "Engineering":"ENGINEERING"})
df["name"] = df["name"].replace(r'_(\d+)', '', regex=True)
# print(df)

# change type
df["age"] = df["age"].astype(int)
# print(df)

# remove duplicates
df = df.drop_duplicates()
# print(df)


df_num_profile = pd.read_csv("numeric_profile.csv")
print(df_num_profile)

# drop columns which are not required
df_filtered_profile = df_num_profile.drop(columns=["mean","std","min","max"])
print(df_filtered_profile)

# drop rows which has null values if not required else fill with default values
df_filtered_profile = df_filtered_profile.dropna(subset=["Missing%"])
df_filtered_profile = df_filtered_profile.fillna({"Outlier%":0})
print(df_filtered_profile)



