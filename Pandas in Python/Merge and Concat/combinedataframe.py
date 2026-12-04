
import pandas as pd 

df1 = pd.DataFrame({
    "Student_id":["101","102"],
    "Name":["Rahul","Amit"]
})

df2 = pd.DataFrame({
    "ID":["101","102"],
    "Marks":["85","90"]
})

print(df1)

print()

print(df2)

result = pd.merge(df1,df2,left_on="Student_id",right_on="ID", how="inner")

print(result)
