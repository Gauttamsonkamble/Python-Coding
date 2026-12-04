
import pandas as pd

students =pd.DataFrame({
"Student_ID": [101, 102,103, 104],
"Name": ["Rahul", "Amit", "Priya", "Sneha"]
})

marks = pd.DataFrame({
"Student_ID": [101, 102,103,105] ,
"Marks":[85, 98, 78, 88]
})


print(students)
print()
print(marks)

print()

result = pd.merge(students,marks,on="Student_ID",how="outer")

print()

print(result)

