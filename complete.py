import csv
minutes=[]
#app name
APP ="Instagram"
#only capital letters because the value is fixed
# the func of with is to open the file and close it automatically after the execution of the code block
#it opens the csv file in read mode 
with open ("digital_behaviour.csv","r") as f: 
    reader =csv.DictReader(f)
    #dictreader is a inbuilt function in python that reads the csv file and returns a dictionary

    for row in reader:
        minutes.append(int(row["Instagram_Minutes"]))

#minutes[start:stop:step] 1 5 1 then 1234 is output if just[:5] it will start with 0 so print including 5 i.e 12345
#by default start is 0 by default step is 1 by deafualt stop is the length of the list
minutes[:7]          
total=sum(minutes)
average=total/len(minutes) 
#10//2=5 it gives floor value of the division
#10/2=5.0 it gives float value of the division
highest=max(minutes)
lowest=min(minutes)
c=0

for i in minutes:
    if i>average:
        c+=1
print(f"highest: {highest}")
print(f"lowest: {lowest}")
print(f"average: {average}")
print(f"number of values above average: {c}")  
