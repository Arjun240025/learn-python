f=open("fruits","w")
f.write("Banana\n")
f.write("Mango")
f.close()

f=open("fruits","r+")#"r+"can both read and write a file
print(f.read())
