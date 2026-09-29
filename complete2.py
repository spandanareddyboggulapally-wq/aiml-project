s="GRIET college Nizampet Hyderabad"
l=[1,2,3,4,5,6,7,8,9]
#output should be teirg egelloc dabaredyh
s.upper().reverse().casefold()#operator chaining
#ans=s.split().upper()
#s.split() gives list 
for i in ["abc","def","ghi"]:
    print(i.upper())
#yield is used to return a generator object which can be iterated over
#packing and packing are used to pass variable number of arguments to a function
#iterators mean an object which can be iterated upon and returns data one element at a time
#iterable is an object which can return an iterator allower
#filter is used to filter the data based on a condition and returns an iterator
#ellipsis is used to represent the absence of a value or a placeholder for future code ... like this 3 dots
#print(" ".join(word[::-1] for word in input().split()))#comprehension
#lamda function is a small anonymous function which can take any number of arguments but can only have one expression
s=[int(num) for num in input().split() if num&1]
s=list(filter(lambda x:x%2==0,s))
