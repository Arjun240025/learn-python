class dad():#hirarchical inheritance
    def money(self):
        print("dads money")
class land():
    def info(self):
        print("info")
class son1(dad,land):#since it used multiple inheritance techniques it is called (hybrid inheritance)
    pass
class son2(dad):
    pass
class son3(dad):
    pass

s2=son2()
s2.money()
s1=son1()
s1.info()