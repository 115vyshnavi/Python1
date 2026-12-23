#syntax =>> file = open("filename", "mode")
#Example =>>file = open("data.txt", "r")

#=================================writing=======================
# if file exists file overwrites 
# if file doesn't exist  -w creates it
#file = open("m3333333333333333.txt", "w")
#file.write("Hi all i'm python developer")
#file.close()

#with open("m3.txt", "w") as file:
#   file.write("python..............")

#============================Reading==========================

#f1 = open("m3.txt", "r")
#print(f1.read())
#f1.close()


#=========================adding new txt==============================


#we can add new data with existing, if there is no file it will create

#with open("m3.txt", "a") as f1:
#     f1.write(" backend")



#==========================creation=============
#creates the file if only there is no file with the name mentioned

# file = open("a2.txt", "x")
# file.write("This file is created using x mode.")
# file.close()


#key difference====

# w: creating a file if there no named file otherwise it will overwrites
# a: creating a file if not exists otherwise it will add the new text
# x: creaing a file and if the file exists returns an error

#Working with Real time scenarios----


# name = input("Enter the name: ")

# with open("a2.txt","a") as file:
#     file.write(name+"\n")

# print("student record saved")



# with open("a2.txt", "r") as file:
#     print(file.read())


#Working with CSV-------------------------
"""
Name,Age, course
vivek,20,aiml
sai, 25, python
"""
"""
import csv

with open("student.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["sai","30","cyber"])
    writer.writerow(["krish","26","ds"])
"""


#Working JSON-----------------------------
'''
import json

student ={
        "name": "ram",
        "age":20
    }

with open("stud.json","w") as stud:
    json.dump(student,  stud)

st2 = {
    "key1": 5678
}

with open("stud.json", "a", "/n") as s2:
    json.dump(st2,s2)
'''