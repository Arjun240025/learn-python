a=[]
print("enter 5 nos:")
for i in range(5):
    num=int(input("enter no:"+str(i+1)))#converts int into strings
    a.append(num)
print(a)
  
sum=0
for i in a:
    sum+=i
print(sum)
print("average=",sum/i)