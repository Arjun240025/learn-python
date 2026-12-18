salary=int(input("enter salary:"))
age=int(input("enter age:"))
if(salary>=20000 or age<=25):
    loan=int(input("loan:"))
    if(loan>=5000):
        print("max loan amt is 50000")
    else:
        print("you are eligible")

else:
    print("you are not eligible")