f=open("fruits","a")#append mode -"a"
f.write("Apple\n")
f.write("Orange\n")
f.close()

f=open("fruits","r+")#"r+"can both read and write a file
print(f.read())#instead of f.read() if we use f.readline()- reads only the first line