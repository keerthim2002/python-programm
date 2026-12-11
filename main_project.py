# import mysql.connector
# import pandas as pd


# conn=mysql.connector.connect(host="localhost" , user="root" , password="Keerthi@1" , database="Hr_data")
# # if conn.is_connected:
# #     print("MYSQL connected successfully")
# # conn.close()

# cursor=conn.cursor()
# cursor.execute("SELECT * FROM hr_employee_data")
# records=cursor.fetchall()

# for row in records:
#     print(row)

# cursor.close()
# conn.close()

# columns = [col[0] for col in cursor.description]
# df=pd.DataFrame(records,columns=columns)
# print(df)


# # print("First five records : ")
# # print(df.head(5))

# # print("Last five records : ")
# # print(df.tail(5))

# # print("Dataset shape : ")
# # print(df.shape)

# # print("Column names : ")
# # print(df.columns)

# # print("Data types :")
# # print(df.dtypes)

# # print("Dataset information : ")
# # print(df.info())

# # missing_values=pd.DataFrame({"Column ": df.columns , "Missing_values" : df.isnull().sum()})
# # print(missing_values)

# # print("Total duplicates : ")
# # print(df.duplicated().sum())

# # print(df.describe())

# # print("Total number of employees")
# total_employees=len(df)
# # print(total_employees)


# emp_left=(df["Attrition"]=="Yes").sum()
# emp_stayed=(df["Attrition"]=="No").sum()

# # print("Total employees who left : ",emp_left)
# # print("Total employees who stayed back : ",emp_stayed)


# attrition_rate=(emp_left/total_employees)*100
# retention_rate=(emp_stayed/total_employees)*100

# # print("Attrition rate : ",round(attrition_rate,2))
# # print("Retention rate : ",round(retention_rate,2))

# # print("Average age : ")
# # print(round(df["Age"].mean(),2))

# # print("Average monthly income : ")
# # print(round(df["MonthlyIncome"].mean(),2))

# # print("Average working years : ")
# # print(round(df["TotalWorkingYears"].mean(),2))

# # print("Average job Satisfaction : ")
# # print(round(df["JobSatisfaction"].mean(),2))

# # print("Average performnace rating : ")
# # print(round(df["PerformanceRating"].mean(),2))



# # DEPARTMENT-WISE ATTRITION

# department_analysis=df.groupby("Department").agg(total_employees=("employee_id" , "count")).reset_index()
# # print(department_analysis)

# employees_left=df[df["Attrition"]=="Yes"].groupby("Department").size().reset_index(name="Employees left")
# # print(employees_left)

# department_analysis=department_analysis.merge(employees_left,on="Department",how="left")
# # print(department_analysis)

# department_analysis["Attrition Rate"] = (department_analysis["Employees left"] /department_analysis["total_employees"]) * 100

# # print(department_analysis.round(2))


# # GENDER-WISE ATTRITION

# gender_analysis=df.groupby("Gender").size().reset_index(name="Total employees")
# # print(gender_analysis)

# employees_left=df[df["Attrition"]=="Yes"].groupby("Gender").size().reset_index(name="employees left")
# # print(employees_left)

# gender_analysis=gender_analysis.merge(employees_left,on="Gender",how="left")
# # print(gender_analysis)


# gender_analysis["Attrition Rate"] = (gender_analysis["employees left"] /gender_analysis["Total employees"]) * 100
# # print(gender_analysis.round(2))


# # OVERTIME-WISE ATTRITION

# overtime_analysis=df.groupby("OverTime").size().reset_index(name="Total employees")
# # print(overtime_analysis)

# employees_left=df[df["Attrition"]=="Yes"].groupby("OverTime").size().reset_index(name="Employees left")
# # print(employees_left)

# overtime_analysis=overtime_analysis.merge(employees_left,on="OverTime",how="left")
# # print(overtime_analysis)

# overtime_analysis["Attrition Rate"] = (overtime_analysis["Employees left"] /overtime_analysis["Total employees"]) * 100

# # print(overtime_analysis.round(2))

# # AGE-WISE ATTRITION

# age_analysis=df.groupby("age_group").size().reset_index(name="Total employees")
# # print(age_analysis)

# employees_left=df[df["Attrition"]=="Yes"].groupby("age_group").size().reset_index(name="Employees left")
# # print(employees_left)

# age_analysis=age_analysis.merge(employees_left,on="age_group",how="left")
# # print(age_analysis)

# age_analysis["Attrition Rate"] = (age_analysis["Employees left"] /age_analysis["Total employees"]) * 100

# # print(age_analysis.round(2))


# # print(df.corr(numeric_only=True))



# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import mean_absolute_error,r2_score


# X= df[["Age", "DailyRate", "DistanceFromHome", "Education", "EnvironmentSatisfaction", "HourlyRate", "JobInvolvement", "JobLevel", 
#        "JobSatisfaction", "MonthlyIncome", "NumCompaniesWorked", "PercentSalaryHike", "PerformanceRating", "RelationshipSatisfaction", 
#        "StockOptionLevel", "TotalWorkingYears", "TrainingTimesLastYear", "WorkLifeBalance", "YearsAtCompany", "YearsInCurrentRole", 
#        "YearsSinceLastPromotion", "YearsWithCurrManager"
# ]]

# y=df['Attrition'].map({"No": 0,"Yes": 1})

# X_train, X_test , y_train , y_test = train_test_split(X,y,test_size=0.2,random_state=42)

# model=LinearRegression()
# model.fit(X_train,y_train)

# predictions=model.predict(X_test)

# # print(y_test.values)
# # print(predictions)

# mae=mean_absolute_error(y_test,predictions)
# r2=r2_score(y_test,predictions)

# # print("Model Evaluation : ")
# # print("MAE : ",mae)
# # print("R2 score : ",r2)


# # PREDICTION

# df["attrition_prob"] = model.predict(X).clip(0, 1).round(4)

# df["risk_level"] = df["attrition_prob"].apply(lambda p: "High" if p >= 0.5 else ("Medium" if p >= 0.25 else "Low"))



# insert_sql = """INSERT INTO attrition_prediction (emp_id, attrition_prob, risk_level) VALUES (%s, %s, %s)
# ON DUPLICATE KEY UPDATE attrition_prob = VALUES(attrition_prob), risk_level = VALUES(risk_level)
# """

# rows = [(int(r.employee_id), float(r.attrition_prob), r.risk_level)for r in df.itertuples()]

# cursor.executemany(insert_sql, rows)
# conn.commit()

# check = pd.read_sql("SELECT * FROM attrition_prediction ORDER BY attrition_prob DESC LIMIT 10", conn)
# # print(check)

# # print(pd.read_sql("SELECT risk_level, COUNT(*) AS employees FROM attrition_prediction GROUP BY risk_level", conn))

# cursor.close()
# conn.close()





