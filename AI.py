# from sklearn.linear_model import LinearRegression
# import numpy as np

# X=np.array([[1],[2],[3],[4]])
# y=np.array([100,200,300,400])

# model=LinearRegression()
# model.fit(X,y)

# prediction=model.predict([[5]])

# print("Predicted Sales : ",prediction)





# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import mean_absolute_error,r2_score


# data={
#     "Month" : [1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9 , 10],
#     "Sales" : [20000,25000,30000,35000,40000,45000,50000,55000,60000,65000]
# }

# df=pd.DataFrame(data)

# print("Original dataset : ")
# print(df)


# X=df[["Month"]]
# y=df[["Sales"]]

# X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)

# model=LinearRegression()
# model.fit(X_train,y_train)

# predictions=model.predict(X_test)

# print("Actual Sales:")
# print(y_test.values)

# print("Predicted sales : ")
# print(predictions)


# mae=mean_absolute_error(y_test,predictions)
# r2=r2_score(y_test,predictions)

# print("Model evaluation : ")
# print("MAE : ",mae)
# print("R2 score : ",r2_score)


# future_prediction=model.predict([[11]])
# print("Predicted sales for the month 11 : ")
# print(future_prediction)


# plt.scatter(X,y,label="ASctual sales")
# plt.plot(X,model.predict(X),label="Regression line")
# plt.xlabel("Month")
# plt.ylabel("Sales")
# plt.title("Sales prediction using linear regression")
# plt.legend()
# plt.show()








