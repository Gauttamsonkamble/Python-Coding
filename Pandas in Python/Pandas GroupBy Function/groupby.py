
import pandas as pd

df = pd.DataFrame(pd.read_excel("Employee.xlsx"))

print(df)

print()

# result = df.groupby("Employee")["Salary"].min()



print()

result = df.groupby("Department")["Salary"].agg(
    ["sum","mean","max","count","min"]
    )

print(result)

df = df.reset_index()

print(df)