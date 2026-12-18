class laptop():
    chargertype="c_type"

    def __init__(self):
        self.brand=""
        self.price=34
    def setprice(self,price):
        self.price=price#hp.price=2000(updated)
    def getprice(self):
        print(self.price)

   #classmethod 
    def setchargertype(cls):#since we are accessing class variable we shouldn't mention self .we instead use cls
        cls.chargertype="B-type"
        print("charger type changed to B")

hp=laptop()
hp.getprice()#not updated
hp.setprice(2000)
hp.getprice()


laptop.setchargertype(laptop)#inside bracket empty
#can be use this way and...
#before changinng the class variable a use decorator(@classmethod) to initialize it as a class method and need not to be called everytime class object is called to display

#also
#befor obj creation
@staticmethod
def info():#this can be accessed without the help of class as it used decoratir(@staticmethod) can be accessed as a direct function
    print("this is laptop class")

hp.info()  
  