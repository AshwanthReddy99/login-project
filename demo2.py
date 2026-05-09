# import pandas as pd
# weekdays={"sunday":1,"monday":2,"tuesday":3,"wednesday":4}
# myvar2=pd.Series(weekdays)
# print(myvar2)




# df = pd.read_json("data.json", lines=True)
# print(df)

# data = {
#     "Name": ["Ash", "Ram"],
#     "Age": [21, 22]
# }

# df = pd.DataFrame(data)
# print(df)

# import pandas as pd
# df=pd.read_json('students.json')
# print(df)


# df=df.drop(columns=['marks','course'])
# print(df)

# import pandas as pd
# df=pd.read_json('students.json')
# print(df)

























# 1
# import pandas as pd
# df = pd.read_excel("students.xlsx")
# print(df)

2
# df = pd.read_excel("students.xlsx", sheet_name="Details")
# print(df)

3
# df=pd.read_excel("students.xlsx",sheet_name=["Sheet1","Details"])
# print(df)

4
# import pandas as pd

# data = pd.read_excel("students.xlsx", sheet_name=["Sheet1", "Details"])
# df = data["Sheet1"]
# df["Marks"] = df["Marks"] + 5
# with pd.ExcelWriter("students.xlsx", mode='a', engine='openpyxl', if_sheet_exists='replace') as writer:
#     df.to_excel(writer, sheet_name="Sheet1", index=False)


5
# Step 1: Create first DataFrame (Students)
# df1 = pd.DataFrame({
#     "ID": [1, 2, 3],
#     "Name": ["Ash", "Ram", "Priya"],
#     "Marks": [85, 78, 92]
# })

# # Step 2: Create second DataFrame (Details)
# df2 = pd.DataFrame({
#     "ID": [1, 2, 3],
#     "City": ["Chennai", "Delhi", "Mumbai"],
#     "Salary": [25000, 30000, 35000]
# })

# # Step 3: Write both into one Excel file with multiple sheets
# with pd.ExcelWriter("students.xlsx", engine="openpyxl") as writer:
#     df1.to_excel(writer, sheet_name="Sheet1", index=False)
#     df2.to_excel(writer, sheet_name="Details", index=False)

# print("Data written successfully!")



#  6
# df = pd.read_excel("students.xlsx", usecols=["Name", "Age"])
# print(df)

# df = pd.read_excel("students.xlsx", nrows=2)
# print(df)


# example

# Full Sheet1 (5 rows)
# df1 = pd.DataFrame({
#     "ID": [1,2,3,4,5],
#     "Name": ["Ashwanth","Ram","Priya","Kiran","Sneha"],
#     "Age": [21,22,20,23,21],
#     "Course": ["Python","Java","Data Science","Python","Java"],
#     "Marks": [90,83,97,93,86]
# })

# # Full Details sheet
# df2 = pd.DataFrame({
#     "ID": [1,2,3,4,5],
#     "City": ["Chennai","Bangalore","Hyderabad","Mumbai","Delhi"],
#     "Salary": [25000,30000,28000,35000,27000]
# })

# # Write back
# with pd.ExcelWriter("students.xlsx", engine="openpyxl") as writer:
#     df1.to_excel(writer, sheet_name="Sheet1", index=False)
#     df2.to_excel(writer, sheet_name="Details", index=False)

# print("Full data restored")

























# from pymongo import MongoClient

# client = MongoClient("mongodb+srv://reddyashwanth1234_db_user:LwxGiBrPKh9qjKNv@cluster0.n4lkl5x.mongodb.net/?appName=Cluster0")

# db = client["RK_IT"]

# employee = db["Employee"]
# student = db["Student"]

# # Insert Employee data
# employee.insert_many([
#     {"id": 1, "name": "Ashwanth", "role": "Developer", "salary": 50000},
#     {"id": 2, "name": "Ram", "role": "Tester", "salary": 40000},
#     {"id": 3, "name": "Priya", "role": "Manager", "salary": 60000}
# ])

# # Insert Student data
# student.insert_many([
#     {"id": 1, "name": "Ash", "marks": 85},
#     {"id": 2, "name": "Ram", "marks": 78},
#     {"id": 3, "name": "Priya", "marks": 92}
# ])

# print("Data inserted successfully!")