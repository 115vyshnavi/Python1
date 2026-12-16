#class method & Static method----------------
#it is a method that operates on the class itself rather than on individual objects
#it takes cls as its 1st parameter
#it uses the @classmenthod decoratot
#it can access and modify class level variables
#oit can be called using either the cls name or an object.
"""
class vehicle:

    

    var = "Hiiiii"
    m = 9

    def __init__(self):
        self.k = 30

    def show(self):
        print(self.k)

    @classmethod
    def display(cls):
        cls.m+=8
        print(cls.var, cls.m)

#vehicle.display()
v1= vehicle()
v1.display()
v1.show()
 """

#static method-------------------------------

"""
CLASS S
stud-->name, roll_num,---instace,
valid_marks

@staticmethod
def vm(marks):
    if marks>=20:
        return 'valid'
"""
"""
class clsname:

    @staticmethod
    def met_name(par):
        stmts
        
"""
#static method belongs to a class doesn't depend on either the obj or the class
#it doesn't take self, cls
#it cannot directly access instance var or cls var
#it can be called using the cls name or an obj
#it's just a utility or a helper fun

#ex1:
"""
class Calc:
    #k = 70

    @staticmethod

    def add(a,b):
        #print(k)
        return a+b+k

res = Calc.add(10,20)
print(res)

"""