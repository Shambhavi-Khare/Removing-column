import pandas as pd
 
Data={'Name':('Shubhi','Avantika','arunita'),
      'Age':(19,20,25),
      'Salary':(50000,25000,30000)}


df=pd.DataFrame(Data)
print(df)

#df.drop(columns=["columnName"],inplace=True)

df.drop(columns=["Salary","Age"],inplace=True)
print(df)