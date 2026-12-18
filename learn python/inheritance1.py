class dad():
    def phone(self):
        print("dads phone")
class mom():
    def sweet(self):
        print("moms sweet")
class son(dad,mom):#inheritance and ram can access both phone and laptop(singlr inheritance)
    def laptop(self):
        print("sons laptop")


ram=son()
ram.phone()
ram.sweet()

#dad used in son only-single inheritance
#dad and mom both used in son-multiple inheritance