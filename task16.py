# SALES ANALYTICS AND DATA PROCESSING SYSTEM

# import pandas as pd

# data=pd.read_csv("sales task.csv")
# df=pd.DataFrame(data)
# print(df)

# print(df.head(5))

# print(df.describe())

# sort_sales=df.sort_values(by="Sales",ascending=False).head(5)
# print(sort_sales)


# print(df.groupby("Region")["Sales"].sum())

# print(df.groupby("Region")["Profit"].mean())

# print(df["Sales"].corr(df["Profit"]))


# df['Date'] = pd.to_datetime(df['Order Date'], format='%Y-%m-%d')
# df['Month_Name'] = df['Date'].dt.month_name()

# print(df['Month_Name'] ) 

# total_sales=df.groupby("Month_Name")["Sales"].sum()
# print(total_sales)


# import matplotlib.pyplot as plt

# plt.plot(total_sales.index,total_sales.values,marker="o")
# plt.title("Monthly Sales")
# plt.xlabel("Month")
# plt.ylabel("Sales")
# plt.grid()
# plt.show()

# plt.hist(df["Quantity"],bins=5)
# plt.title("Quantity distribution")
# plt.xlabel("Quantity")
# plt.show()

# plt.scatter(df["Sales"],df["Profit"],marker="x",s=50)
# plt.title("Sales vs Profit")
# plt.xlabel("Sales")
# plt.ylabel("Profit")
# plt.show()

# plt.boxplot(df["Profit"])
# plt.title("Profit distribution")
# plt.ylabel("Profit")
# plt.show()

# import seaborn as sns

# corr=df.corr(numeric_only=True)
# print(corr)

# sns.heatmap(corr,annot=True,cmap="coolwarm")
# plt.title("Correlation heatwarm")
# plt.show()



# WEB SCRAPING

# import requests
# from bs4 import BeautifulSoup
# url="https://books.toscrape.com/"

# response=requests.get(url,timeout=15)

# if response.status_code==200:
#     print("website assecced successfully")

#     soup=BeautifulSoup(response.text,"html.parser")

#     products=soup.find_all("article" , class_="product_pod")

#     product_data=[]

#     for product in products:
#         name=product.h3.a["title"]

#         price=product.find("p",class_="price_color").text.strip()

#         rating_element=product.find("p",class_="star_rating")

#         rating=rating_element["class"][1] if rating_element else None

#         product_data.append({"Product name" : name , "Price" : price , "Rating" : rating})


#     product_df=pd.DataFrame(product_data)
#     print(product_df)

#     product_df.to_csv("scrapped product.csv",index=False)

# else:
#     print("Failed to access website")
#     print("Status code",response.status_code)


# from pyspark.sql import SparkSession
# from pyspark.sql.functions import sum, avg , col

# Create SparkSession
# spark = SparkSession.builder \
#     .appName("Sales Analytics System") \
#     .master("local[*]") \
#     .getOrCreate()

# print("SparkSession Created Successfully")


# spark_df = spark.read \
#     .option("header", True) \
#     .option("inferSchema", True) \
#     .csv("sales task.csv")

# print("PYSPARK DATAFRAME")

# spark_df.show(5)

# spark_df.printSchema()


# high_sales = spark_df.filter(col("Sales") > 30000)

# print("SALES GREATER THAN 30000")

# high_sales.show()


# spark_region_analysis = spark_df.groupBy("Region").agg(sum("Sales").alias("Total_Sales"),avg("Profit").alias("Average_Profit"))

# print("REGION-WISE SALES AND PROFIT")

# spark_region_analysis.show()

# spark.stop()

# print("SparkSession Closed Successfully")