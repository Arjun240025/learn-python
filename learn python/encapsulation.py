#pg 1
class company():
    def __init__(self):
        self.companyname="google"#if directly declared here not to be initialized with self
c1=company()                # "__"turnd declared variable into private variable here company name is a private variable 
c1.companyname="gooooogle"
print(c1.companyname)

#pg2
class company():
    def __init__(self):
        self.__companyname="google"#if directly declared here not to be initialized with self
    def companyname(self):
        print(self.__companyname)#because of this underscore it can accessed only within class as it is private
c1=company()  
c1.companyname()              


#"__"(double underscore)-private
#"_"(single underscore)-protected (child classses can also access them)
#" "(no underscore)-public