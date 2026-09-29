import pandas as pd
df=pd.read_csv("digital_behaviour.csv")
df.head() #this will print the first 5 rows of the dataframe
df.tail()
df.columns
df[["Instagram_Minutes","Study_Minutes"]].describe #this will print only the columns Instagram_Minutes and Study_Minutes
#df[["Instagram_Minutes","Study_Minutes"]]
#how to write without double brackets that both columns will be printed
string_columns = ["Instagram_Minutes","Study_Minutes"]# both are same
df[string_columns]
#how to total time of instagram all days
df["Instagram_Minutes"].sum()
round(df["Study_Minutes"].mean(), 3) #rounding to 3 decimal places
df["Instagram_Minutes"].max()
#show only instagram  days above 100 minutes 
df[df["Instagram_Minutes"] > 100] #how that works is that the condition inside the brackets will return a boolean series with True and False values and then the df will be filtered based on that boolean series
print(df[df["Instagram_Minutes"] > 100][["Date","Instagram_Minutes"]]) #this will print only the Date and Instagram_Minutes columns for the days where Instagram_Minutes is greater than 100

print(f"total instagram minutes: {df['Instagram_Minutes'].sum()}, average study minutes: {round(df['Study_Minutes'].mean(), 3)}, max instagram minutes: {df['Instagram_Minutes'].max()}")