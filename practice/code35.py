class Student:
    college_name = "JNTU"  # Class variable (anni objects ki common)

    def __init__(self, name):
        self.name = name   # Instance variable (prathi student ki veru)

    # Class Method
    @classmethod
    def change_college(cls, new_name):
        cls.college_name = new_name  # Class variable ni update chesthundi

s1 = Student("Ram")
s2 = Student("Sai")

print(s1.college_name)  # Output: JNTU
print(s2.college_name)  # Output: JNTU

# Class method ni direct ga Class name tho call cheddam
Student.change_college("OU")

# Ippudu andhariki college name change ayipothundi!
print(s1.college_name)  # Output: OU
print(s2.college_name)  # Output: OU
