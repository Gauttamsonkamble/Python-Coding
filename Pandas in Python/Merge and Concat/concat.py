
import pandas as pd 

class_a = pd.DataFrame({
    "ID":[101,102],
    "Names":["Rahul","Amit"]
})

class_b = pd.DataFrame({
    "ID":[103,104],
    "Names":["Priya","Sneha"]
})

result = pd.concat([class_a,class_b],axis=0,ignore_index=True)

print(result)
