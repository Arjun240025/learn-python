class laptop():
    def __init__(self):#this is a constructor used along with double underscores
        self.price=20000
        self.ram=""    #since it is automatically calles after object creation the variables needed to be modified can be stored using self keyword
    def display(self):
        print("price=",self.price)
        print("ram=",self.ram)#self.ram here self calls the currently called object such as hp.display(hp)

hp=laptop()#if we assign class to the object the constructor is automatically called 
dell=laptop()
hp.price=60000
hp.ram="8gb"
dell.price=75000
dell.ram="16gb"

hp.display()
dell.display()#since dell is called after hp ,hp is assigned first and dell is asigned next