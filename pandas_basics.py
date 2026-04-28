import pandas as pd

# # # Create a DataFrame manually
# # data = {
# #     "name":    ["Moin", "Ali", "Sara", "John"],
# #     "age":     [22, 25, 28, 30],
# #     "salary":  [30000, 45000, 60000, 75000],
# #     "city":    ["Delhi", "Mumbai", "Delhi", "Pune"]
# # }

# # df = pd.DataFrame(data)
# # # print(df)
# # # print("\n")

# # # Basic info
# # # print(df.shape)       # (4, 4) — 4 rows, 4 columns
# # # print(df.columns)     # column names
# # # print(df.dtypes)      # data type of each column
# # # print("\n")

# # # First 2 rows
# # # print(df.head(2))

# # # Last 2 rows
# # # print(df.tail(2))

# # # print(df["name"])
# # # print(type(df["name"]))

# # # Select multiple columns — returns a DataFrame (2D)
# # # print(df[["name", "salary"]])

# # # Select rows by index number — iloc (integer location)
# # # print(df.iloc[0])
# # # print(df.iloc[0:2])         # first two rows

# # # Select rows by condition — most powerful feature
# # # print(df[df["age"] > 24])
# # # print(df[df["city"] == "Delhi"])

# # # print(df[(df["age"] > 22) & (df["salary"] > 40_000)])

# # # Add a new column
# # df["experience"] = [1, 3, 5, 7]
# # print(df, end="\n\n")

# # # Modify a column — give everyone a 10% raise
# # df["salary"] = df["salary"] * 1.10
# # print(df, end="\n\n")

# # # Drop a column — axis=1 means column, axis=0 means row
# # df = df.drop("experience", axis=1)
# # print(df, end="\n\n")

# # # Drop a row by index
# # df = df.drop(0, axis=0)
# # print(df, end="\n\n")

# # Create a DataFrame with missing values
# data2 = {
#     "name":   ["Moin", "Ali", "Sara", "John", "Zara"],
#     "age":    [22, None, 28, 30, None],
#     "salary": [30000, 45000, None, 75000, 50000],
#     "city":   ["Delhi", "Mumbai", None, "Pune", "Delhi"]
# }

# df2 = pd.DataFrame(data2)
# print(df2, end="\n\n")

# # Check where values are missing
# print(df2.isnull())
# print("\n")

# # Count missing values per column
# print(df2.isnull().sum())
# print("\n")

# # Option 1 — Drop rows with ANY missing value
# print(df2.dropna())
# print("\n")

# # Option 2 — Fill missing values
# df3 = df2.copy()
# df3["age"] = df3["age"].fillna(df3["age"].mean())
# df3["salary"] = df3["salary"].fillna(df3["salary"].mean())
# df3["city"] = df3["city"].fillna("Unknown")

# print(df3)

data3 = {
    "name":    ["Moin", "Ali", "Sara", "John", "Zara"],
    "city":    ["Delhi", "Mumbai", "Delhi", "Pune", "Delhi"],
    "salary":  [30000, 45000, 60000, 75000, 50000],
    "age":     [22, 25, 28, 30, 24]
}

df4 = pd.DataFrame(data3)

# describe — summary statistics of entire DataFrame
print(df4.describe())
print("\n")

# groupby — group rows by a column, then aggregate
print(df4.groupby("city")["salary"].mean()) # average salary per city
print("\n")
print(df4.groupby("city")["salary"].max())  # max salary per city
print("\n")
print(df4.groupby("city").agg({
    "salary": "mean",
    "age": "mean"
}))