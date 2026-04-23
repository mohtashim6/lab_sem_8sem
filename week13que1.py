import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import MinMaxScaler
np.random.seed(42)
data = {
    "Age":np.random.randint(18,65 ,100),
    "Salary": np.random.randint(20000 , 200000 , 100),
    "Experience":np.random.randint(1 , 20 , 100)
}

df = pd.DataFrame(data)
# print(df.head())
scaler = StandardScaler()
scaled_data = scaler.fit_transform(df)
scaled_df = pd.DataFrame(scaled_data , columns=df.columns)
# print("standarized data :\n",scaled_df)
scaler2 = MinMaxScaler()
scaled_data2 = scaler2.fit_transform(df)
scaled_df2 = pd.DataFrame(scaled_data2 , columns=df.columns)
# print("normalized data : \n" , scaled_df2)
X = scaled_df.drop("Age" , axis=1)
Y = scaled_df["Age"]
x_train , x_test , y_train , y_test = train_test_split(X , Y , test_size=0.3 , random_state=42)
model1 = LinearRegression(fit_intercept=True)
model1.fit(x_train , y_train)
predicted_value_test_data = model1.predict(x_test)
predicted_value_traini_data = model1.predict(x_train)
mae1 = mean_absolute_error(y_test , predicted_value_test_data)
mae2 = mean_absolute_error(y_train , predicted_value_traini_data)
print("error on test data prediction :",mae1)
print("error on train data prediction",mae2)
