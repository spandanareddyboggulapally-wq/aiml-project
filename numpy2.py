import csv
import numpy as np
insta_list=[]
study_time=[]
with open ("digital_behaviour.csv","r") as f:
    reader =csv.DictReader(f)
    for row in reader:
        insta_list.append(int(row["Instagram_Minutes"]))
        study_time.append(int(row["Study_Minutes"]))
        #slicing to take only the first 7 values of the list
        insta_list = insta_list[:7]
        study_time = study_time[:7]#both are lists of length 7 now
#converting the list to numpy array because numpy array is more efficient than list and it has more functionalities than list
insta_array = np.array(insta_list)
study_array = np.array(study_time)
#total = np.sum(insta_array) 
total=insta_array.sum()     #both are same
average=total/len(insta_array)
#average=insta_array.mean()  #both are same
highest=insta_array.max() 
lowest=insta_array.min()  
print(f"highest: {highest}",f"lowest: {lowest}",f"average: {average}",f"total: {total}")
insta_array[0]
insta_array[-1]
insta_array[0:3] #slicing to take the first 3 values of the array
#how to print last 2 values of the array
insta_array[-2:] #slicing to take the last 2 values of the array
#how to print 2 3 4 values of the array
insta_array[1:4] #slicing to take the 2nd, 3rd and 4th values of the array
#covert every insta value from minutes to hours
insta_array_hours = insta_array / 60# this line will convert every value in the insta_array from minutes to hours by dividing each value by 60
#how this works is that the division operator is overloaded in numpy and it will divide each value in the array by 60 and return a new array with the result
# how to subtract insta min from study min
study_minus_insta = study_array - insta_array   
#how to check each value in the insta_array is greater than 100 or not
greater_than_100 = insta_array > 100 #this will return a boolean array with  tf values
#[val for val in greater_than_100 if val] this will return a list of values which are greater than 100
[val for val in insta_array if val>100]#this will return a list of values which are greater than 100
#what is the diffrence between the above two lines is that the first line will return a boolean array with True and False values and the second line will return a list of values which are greater than 100
#[10,110,120,30,50,149,16]

greater_than_100_values = insta_array[insta_array > 100] #this will return a new array with values which are greater than 100
c=0;

 #show me only days that were above 100 min
days_above_100 = insta_array[insta_array > 100]
#days above average
days_above_average = insta_array[insta_array > average]
#what is help is help(np.array) it will give you all the methods and attributes of the numpy array
print(f"insta_array: {insta_array,} \nstudy_array: {study_array,} \n insta_array_hours: {insta_array_hours,}\n study_minus_insta: {study_minus_insta,} \n greater_than_100: {greater_than_100,}\n greater_than_100_values: {greater_than_100_values,} \n days_above_100: {days_above_100,} \n days_above_average: {days_above_average,}\n insta_array[insta_array > 100]: {insta_array[insta_array > 100],}\n insta_array[insta_array > average]: {insta_array[insta_array > average],}") 
