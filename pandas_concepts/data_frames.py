import pandas as pd

#Data Frames - Data frames are 2 dimensions. we can consider it as rows and columns as in spreadsheet

dict = {
    "Name" : ["Joe", "Ben","Ole"],
    "Age" : [26, 32, 40]
}

#structure
df = pd.DataFrame(dict)
df = pd.DataFrame(dict, index=["Employee 1", "Employee 2", "Employee 3"])
# print(df)

#access
# print(df.loc["Employee 1"])
# print(df.iloc[1])


#update
#columns
df["Industry"] = ["Sports", "Corporate", "Music"]
#rows
new_rows = pd.DataFrame([
    {"Name":"Jack", "Age":33, "Industry":"Sports"},
    {"Name":"Chris", "Age":29, "Industry":"Sports"}
  ], index=["Employee 4", "Employee 5"]
)
df = pd.concat([df, new_rows])
print(df)

#filtering
print(df[df["Age"] < 30])
print(df[df["Industry"] == "Music"])

