import pandas as pd

df_num_profile = pd.read_csv("numeric_profile.csv")
# df_num_profile = pd.read_csv("numeric_profile.csv", index_col="Metrics") #specific column for identification

print(df_num_profile)

#access
# print(df_num_profile["Outlier%"])
# print(df_num_profile[["Metrics", "Outlier%"]])
#print(df_num_profile.iloc[:, 0:7])


# print(df_num_profile.loc["average_read_bytes"])
# print(df_num_profile.loc[["average_read_bytes", "write_iops"]])
# print(df_num_profile.loc["average_read_bytes":"read_iops", ["mean","std","mean"]])
# print(df_num_profile.loc["average_read_bytes":"read_iops", "mean":"min"])
# print(df_num_profile.iloc[2:5, 1:6])

#exercise
user_input = int(input("Enter number between 0-14 : "))

try :
    print(df_num_profile.iloc[user_input])
except KeyError :
    print("Wrong number")


