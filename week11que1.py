import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error , root_mean_squared_error

data = {
    "hours_study" : [2,3,4,5,6,7,8,9],
    "marks" : [48,54,60,66,75,85,92,99]
}
df = pd.DataFrame(data)
X = df.drop("marks" , axis=1)
y = df.drop("hours_study" , axis=1)
# print(X)
# print(y)
X_train , X_test , y_train , y_test = train_test_split(X , y , test_size=0.3 , random_state=42)
model = LinearRegression()
model.fit(X_train , y_train)
y_predict = model.predict(X_test)
# print(y_test)
# print(y_predict)
mae = mean_absolute_error(y_test , y_predict)
rmse = root_mean_squared_error(y_test , y_predict)

model2 = RandomForestRegressor()
model2.fit(X_train , y_train)
model2_predicted_value = model2.predict(X_test)
# print(y_test)
# print(model2_predicted_value)
# mae2 = mean_absolute_error(y_test , model2_predicted_value)
# rmse2 = root_mean_squared_error(y_test , model2_predicted_value)
# print("mean absolute errorof linear regression :" , mae )
# print("mean absolute error of random forest regression : ",mae2)
# print("root mean squared error of the linear regression model : " , rmse)
# print("Root mean squraed erro for the random forest regression model: ",rmse2 )
n = np.array([[5]])
m=model.predict(n)
print(m)