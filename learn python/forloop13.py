a=[]
n_term=int(input("enter the value of n:"))
for i in range(n_term):
        num=int(input("enter num"+str(i+1)))
        a.append(num)
print(a)

sum=0
for i in a:
    sum+=i
print(sum)
