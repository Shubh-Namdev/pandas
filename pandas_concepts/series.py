import pandas as pd

#Series - A series is a 1d array with indexed or we can consider it as a single column with multi rows
#         in a spreadsheet


numbers = [100,145,167,200]
strs = ["add","sub","mul","div"]

series = pd.Series(numbers)
series_strs = pd.Series(strs)

series_with_label = pd.Series(numbers, index=["a","b","c","d"])
series_with_rooms = pd.Series(numbers, index=["room #1","room #2","room #3","room #4"])
# print(series_with_rooms)

#using labels
# print(series.loc[0])
# print(series_with_label.loc["d"])
# print(series_with_rooms.loc["room #2"])

#using index
# print(series.iloc[0])
# print(series_with_label.iloc[3])
# print(series_with_rooms.iloc[1])

series_with_rooms["room #3"] = 501
# print(series_with_rooms)

# print(series_with_rooms[series_with_rooms < 500])
# print(series_strs[series_strs == "sub"])


#dict
calories = {"Day 1":1780, "Day 2":2100, "Day 3":1680, "Day 4":2200}
series_dict = pd.Series(calories)

print(series_dict)