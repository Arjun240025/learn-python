a=[1,2,3,4,5,6.7,8]
a.append(12)
print(a)
a.insert(0,11) 
print(a)
a[0]=12
print(a)
a.pop(3)#onlu a.pop()without parameters removes last element automatically
print(a)


#extend run seperateley
a=[1,2,3,4,5,6]
b=[11,22,33,44]
a.extend(b)
print(a)