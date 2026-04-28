import pandas as pd
import seaborn as sns
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

df = sns.load_dataset("titanic")

# print(df.shape)
# print(df.columns.to_list())
# print("\n")
# print(df.head())
# print("\n")
# print(df.isnull().sum())

# Data Cleaning
print("\n\nData Cleaning .. \n\n")
df = df[["survived", "pclass", "sex", "age", "fare"]]

# Fill missing age with mean
df["age"] = df["age"].fillna(df["age"].mean())

df["sex"] = df["sex"].map({"male": 0, "female": 1})

print(df.shape)
print(df.isnull().sum())
print(df.head())

X = df[["pclass", "sex", "age", "fare"]]
y = df["survived"]

X_train, X_test, y_train, y_test = train_test_split( X, y, test_size=0.2, random_state=42)

print("Training Sample", len(X_train))
print("Testing Sample", len(X_test))


model = DecisionTreeClassifier(random_state=42, max_depth=5)
model.fit(X_train, y_train)
print("Model trained.")
train_predictions = model.predict(X_train)
test_predictions = model.predict(X_test)
train_accuracy = accuracy_score(y_train, train_predictions)
test_accuracy = accuracy_score(y_test, test_predictions)
print(f"Training Accuracy: {train_accuracy * 100:.2f}%")
print(f"Testing Accuracy:  {test_accuracy * 100:.2f}%")


###########################################
######### Choosing right max_depth ########
###########################################
# for depth in [2, 3, 4, 5, 6, 7, 8, 10]:
#     model = DecisionTreeClassifier(random_state=42, max_depth=depth)
#     model.fit(X_train, y_train)
#     acc = accuracy_score(y_test, model.predict(X_test))
#     print(f"max_depth={depth} → Testing Accuracy: {acc*100:.2f}%")


# Predict a new passenger
passenger = pd.DataFrame([[3, 0, 22, 7.25]], columns=["pclass", "sex", "age", "fare"])

result = model.predict(passenger)

print("Survived" if result[0] == 1 else "Did not survive")
