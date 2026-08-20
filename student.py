"""
    .Student create karo
    .Name, age, course, marks store karo
    .Student details show karo
    .Marks update karo
    .Pass/Fail check karo
    .@staticmethod se koi common utility method banao
"""

class Student:
    
    roll_number = 0
    
    @staticmethod
    def create_student():
        
        name = input("Enter Name: ")
        try:
            age = int(input("Enter Age: "))
        except:
            print("Please Enter The Vailed Age!")
            return
        
        gender = input("Enter Gender: ")
        course = input("Enter Your Course: ")
        marks = int(input("Enter Marks: "))
        Student.roll_number += 1
        print(f"Your Roll Number Is: {Student.roll_number}")
        
        with open("info.txt","a") as f:
            f.write(
                f"Student Name: {name} \n"
                f"Roll Number: {Student.roll_number} \n"
                f"Age: {age} \n"
                f"Gender: {gender} \n"
                f"Course: {course} \n"
                f"Marks: {marks} \n"
                f"{'_'*30}\n"
            )
        
        
    @staticmethod
    def show_details():
        check = int(input("Please Enter Your Roll: "))
        if check == Student.roll_number:
            with open("info.txt","r") as f:
                lines = f.readlines()
                deta = []
                    
                for line in lines:
                    if f"Roll Number: {check}" in line:
                        deta.append(line)
                    elif deta:
                            deta.append(line)
                if "_"*30 in line:
                    print(" ".join(deta))
                    deta = []
s1 = Student()
s1.create_student()
s1.show_details()