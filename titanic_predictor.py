import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
df = pd.read_csv("titanic.csv")
df["Sex"] = df["Sex"].map({
    "male": 0,
    "female" : 1
})

x = df[["Pclass", "Sex" , "Age" , "Fare"]]
y = df["Survived"]
x_train, x_test, y_train, y_test = train_test_split(x,y,test_size = 0.2,random_state=42)
model = DecisionTreeClassifier()

model.fit(x_train,y_train)

y_pred = model.predict(x_test)

accuracy=accuracy_score(y_test,y_pred)

print("Accuracy: ", accuracy)

pclass = int(input("Enter Passenger Class(1/2/3): "))
sex = input("Enter Sex (male/female: )").lower()
age = float(input("Enter Age: "))
fare = float(input("Enter Fare: "))

if sex == "male":
    sex = 0
else:
    sex = 1

prediction = model.predict([[pclass,sex,age,fare]])

if prediction[0]==1:
    print("\nPrediction : Survived")
else:
    print("\nPrediction : Did Not Survive")
