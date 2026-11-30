# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import mean_absolute_error,r2_score


# data=pd.read_csv("house_price_prediction.csv")
# df=pd.DataFrame(data)
# print('Original data')
# print(df)

# X=df[["House Size (sq. ft.)", "Bedrooms" ,"Bathrooms" , "House Age (years)" , "Distance to City Center (km)",
#       "Nearby Facilities Score (1-5)"]]

# y=df["House Price (INR)"]

# X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)

# model=LinearRegression()
# model.fit(X_train,y_train)

# predictions=model.predict(X_test)

# print("Actual sales")
# print(y_test.values)

# print("Predicted sales")
# print(predictions)


# mae=mean_absolute_error(y_test,predictions)
# r2=r2_score(y_test,predictions)

# print("Model evaluation")
# print("MAE : ",mae)
# print("R2 score : ",r2_score)

# future_prediction=model.predict([[3000 , 6 , 5 , 20 , 15 , 6]])

# print("Predicted sales : ")
# print(future_prediction)


# plt.scatter(X["House Size (sq. ft.)"],y,label="actual sales")
# plt.xlabel("House size")
# plt.ylabel("PRICE")
# plt.legend()
# plt.show()