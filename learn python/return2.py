s_name="aaa"
s_pass="123"

uname=input("enter uname:")
upass=input("enter upass")

def validate():
    if(s_name==uname and s_pass==upass):
        return True
    else:
        return False
a=validate()
print(a)