
import pandas as pd 

df1 = pd.DataFrame({
    "Names":["Rahul","Amit"],
    "Age":[25,26]
})

df2 =pd.DataFrame({
    "Names":["Priya","Sneha"],
    "City":["Pune","Mumbai"]
})

result = pd.concat([df1,df2],axis=0,ignore_index=True,join="outer")

print(result)