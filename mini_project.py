# import mysql.connector
# import pandas as pd
# conn=mysql.connector.connect(host="localhost" , user="root" , password="Keerthi@1" , database="ecommerce_db")
# if conn.is_connected:
#     print("MYSQL connected successfully")
# conn.close()

# cursor=conn.cursor()
# cursor.execute("SELECT * FROM ecomm_sales")
# records=cursor.fetchall()

# for row in records:
#     print(row)

# cursor.close()
# conn.close()

# columns = [col[0] for col in cursor.description]
# df=pd.DataFrame(records,columns=columns)
# print(df)

# print(df.info())
# print(df.describe())
# print(df.isnull().sum())
# print(df.corr(numeric_only=True))
# print(df.columns)

# import matplotlib.pyplot as plt
# import seaborn as sns

# sns.barplot(data=df,x="Region",y="Sales",)
# plt.title("Sales by region")
# plt.show()


# sns.countplot(x="Category",data=df,palette="Set1")
# plt.title("Category count" )
# plt.show()


# sns.lineplot(x="Region",y="Sales",data=df)
# plt.title("Region wise sales trend")
# plt.show()