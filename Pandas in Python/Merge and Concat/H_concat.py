
import pandas as pd 

df1 = pd.DataFrame({
    "Names":["Rahul","Amit","Priya"]
})

df2 =pd.DataFrame({
    "Marks":[85,90,78]
})

result = pd.concat([df1,df2],axis=1)

print(result)