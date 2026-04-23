import pandas as pd
import numpy as np
from numpy import random as rd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score , precision_score , recall_score , f1_score , confusion_matrix , ConfusionMatrixDisplay)
from sklearn.preprocessing import StandardScaler
np.random.seed(42)
data = {
    "monthly_income" :rd.randint(20000 , 150000 , 100),
    "technical_background" : rd.choice([0,1] , 100),
    "work_from_home" :rd.choice([0,1],100),
    "age" : rd.randint(18 , 50 , 100),
    "student" : rd.choice([0,1],100)
}
df = pd.DataFrame(data)
df["will_buy_laptop"] = (
    (df["monthly_income"] > 60000 ).astype(int)+
    (df["age"] > 25).astype(int)+
    (df["technical_background"]==1).astype(int)+
    (df["work_from_home"]==1).astype(int)+
    (df["student"]==1).astype(int)
    
)
df["will_buy_laptop"] = (df["will_buy_laptop"]>=2).astype(int)
# print(df.head(20))
X = df.drop("will_buy_laptop" , axis =1)
y = df["will_buy_laptop"]
x_train , x_test , y_train , y_test = train_test_split(X , y , test_size=0.3 , random_state=45)
scaler = StandardScaler()
x_train_scaled = scaler.fit_transform(x_train)
x_test_scaled = scaler.transform(x_test)
model = LogisticRegression(C=5)
model.fit(x_train_scaled , y_train)
predicted_value = model.predict(x_test_scaled)
# print(predicted_value)
# print(y_test)
acc = accuracy_score(y_test , predicted_value)
precision = precision_score(y_test , predicted_value)
f1_scr = f1_score(y_test , predicted_value)
cm = confusion_matrix(y_test , predicted_value)
print("\nConfusion Matrix:\n", cm)
print(acc)
# print(x_test)
disp = ConfusionMatrixDisplay(confusion_matrix=cm)
disp.plot(cmap='Blues')
plt.title("confusion matrix - laptop purchase prediction")
plt.show()
