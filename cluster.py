# K-means clustering model

# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.cluster import KMeans

# data={
#     "Income" : [20 , 30 , 25 , 80 , 90 , 85],
#     "Spending" : [5 , 10 , 8 , 60 , 70 , 65]
# }

# df=pd.DataFrame(data)
# print(df)


# kmeans=KMeans(n_clusters=2,random_state=42,n_init=10)

# df["Cluster"]=kmeans.fit_predict(df)
# print(df)

# plt.scatter(df["Income"],df["Spending"],c=df["Cluster"])
# plt.xlabel("Income")
# plt.ylabel("Spending")
# plt.title("Customer segmentation using K-Means")
# plt.show()





# inertia_values=[]

# for k in range(1,6):
#     model=KMeans(n_clusters=k,random_state=42,n_init=10)

#     model.fit(df[["Income" , "Spending"]])
#     inertia_values.append(model.inertia_)


# plt.plot(range(1,6),inertia_values,marker="o")
# plt.xlabel("Number of cluster")
# plt.ylabel("Inertia")
# plt.title("Elbow method")
# plt.show()



