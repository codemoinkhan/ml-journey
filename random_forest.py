import pandas as pd
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Data loading
df = sns.load_dataset("titanic")

# Data cleaning
df = df[["survived", "pclass", "sex", "age", "fare"]]
df["age"] = df["age"].fillna(df["age"].mean())
df["sex"] = df["sex"].map({"male": 0, "female": 1})
print(df.head())


# Data splitting
X = df[["pclass", "sex", "age", "fare"]]
y = df["survived"]
X_train, X_test, y_train, y_test = train_test_split( X, y, test_size=0.2, random_state=42)

#######################################################
##################### FIND DEPTH ######################
#######################################################
# for depth in range(3, 14):
#     rf = RandomForestClassifier(n_estimators=100, max_depth=depth, random_state=42)
#     rf.fit(X_train, y_train)
#     train_acc = accuracy_score(y_train, rf.predict(X_train))
#     test_acc  = accuracy_score(y_test, rf.predict(X_test))
#     print(f"max_depth={depth} → Train: {train_acc*100:.2f}%  Test: {test_acc*100:.2f}%")


# Model training
rf_model = RandomForestClassifier(random_state=42, n_estimators=100, max_depth=7)
rf_model.fit(X_train, y_train)

# Model prediction
train_prediction = rf_model.predict(X_train)
test_prediction = rf_model.predict(X_test)

# Model Accuracy
train_accuracy = accuracy_score(y_train, train_prediction)
test_accuracy = accuracy_score(y_test, test_prediction)

print(f"Training Accuracy:  {train_accuracy*100:.2f}%")
print(f"Testing Accuracy:   {test_accuracy*100:.02f}%")


passenger_jack = pd.DataFrame([[3, 0, 22, 7.25]], columns=["pclass", "sex", "age", "fare"])
passenger_rose = pd.DataFrame([[1, 1, 38, 71.28]], columns=["pclass", "sex", "age", "fare"])

result1 = rf_model.predict(passenger_jack)
result2 = rf_model.predict(passenger_rose)

print("JACK survived." if result1[0]==1 else "JACK did not survive")
print("ROSE survived." if result2[0]==1 else "ROSE did not survive")