# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.__marks=marks #for encapultion
#         self.marks=marks
#     def display(self):
#         print("Name:",self.name)
#         print("Marks:",self.marks)
#     def getmarks(self):#getter 
#         return self.marks
#     def setmarks(self,marks): # Setter
#         if marks >=0 and marks<=100:
#             self.__marks=marks

# s1=student("Ram",50)

# # print(s1.getmarks())
# # print(s1.setmarks(70))
# # print(s1.getmarks())
# s1.display()


# class employee:
#     def __init__(self,name,salary):
#         self.name=name
#         self.salary=salary
#     def dispaly(self):
#         print("Name: ",self.name)
#         print("Salary:",self.salary)

# class manager(employee):
#     def __init__(self,name,salary,dept):
#         super().__init__(name,salary)
#         self.dept=dept
#     def dispaly(self):
#         super().dispaly()
#         print("Employee Dts",self.dept)



# # s1=employee("Raju",5000)
# # s1.dispaly()
# s1=manager("Sham",10000,"IT")
# s1.dispaly()


# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks

# class college:
#     def __init__(self):
#         self.student=[]

#     def add_student(self,student):
#         self.student.append(student)

#     def display_student(self):
#         for student in self.student:
#             print(student.name,student.marks)


# s1=student("Rahul",100)
# s2=student("Shaunak",75)

# c1=college()
# c1.add_student(s1)
# c1.add_student(s2)
# c1.display_student()


# class student:
#     def __init__(self,name,marks):
#         self.name=name

#         if marks < 0 or marks >100:
#             raise ValueError("invalid marks")
#         self.marks=marks


# try:
#     s1=student("Ram",71)
#     print(s1.name,s1.marks)

# except ValueError as e:
#     print(e)

# finally:
#     print("Program completed")



# import datetime

# class student:
#     def __init__(self,name):
#         self.name=name
#         self.addmission_date=datetime.date.today()

#     def display(self):
#         print("Name:",self.name)
#         print("Admission Date:",self.addmission_date)


# s1=student("Rahul")
# s2=student("Rohit")

# s1.display()
# s2.display()


# class student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks

#     def calculate_grade(self):
#         if self.marks >= 75:
#             return "Grade A"
#         elif self.marks >= 60:
#             return "Grade B"
#         elif self.marks >= 40:
#             return "Grade C"
#         else:
#             return "Fail"
#     def display(self):
#         print("Name:",self.name)
#         print("Marks:",self.marks)
#         print("Grade",self.calculate_grade())
# s1=student("Rahul",50)
# s1.display()
        

# class student:
#     college="IMCC"

#     @classmethod
#     def change_clg(cls,name):
#         cls.college=name
# student.change_clg("SPPU")
# print(student.college)

# import threading
# import time

# def display_msg():
#     for i in range(3):
#         print("Hello Student")
#         time.sleep(2)

# t1=threading.Thread(target=display_msg)
# t1.start()
# t1.join()
# print("Program completed")

# import datetime

# class student:
#     def __init__(self,rollno,name,marks):
#         self.rollno=rollno
#         self.name=name
#         if marks <0 or marks >100:
#             raise ValueError("Invlaid Marks")
#         self.__marks=marks

#         self.addmission_date=datetime.date.today()

        
        

#     def display(self):
#         print("Roll No:",self.rollno)
#         print("Name:",self.name)
#         print("Marks:",self.__marks)
#         print("Grade",self.calculate_grade())
#         print("Date of Admission:",self.addmission_date)
#         print("\n")

#     def getmarks(self):
#         return self.__marks

#     def setmarks(self,marks):
#         if marks >=0 and marks <=100:
#             self.__marks=marks
#         else:
#             print("Invalid marks")

#     def calculate_grade(self):
#         if self.__marks>=75:
#             return "Grade A"
#         elif self.__marks >=60:
#             return "Grade B"
#         elif self.__marks >=40:
#             return "Grade C"
#         else:
#             return "Fail"
# class college:
#     def __init__(self):
#         self.students=[]

#     def add_students(self,student):
#         self.students.append(student)

#     def display_student(self):
#         for student in self.students:
#             student.display()
        
        
    
# s1=student(101,"Ram",75)
# s2=student(102,"Rahul",65)

# s1.display()
# s2.display()
# # print(s1.getmarks())
# # s2.setmarks(85)
# # print("updated marks",s2.getmarks())

# # c1=college()
# # c1.add_students(s1)
# # c1.add_students(s2)

# # c1.display_student()

# try:
#     s3=student(150,"Sam",1020)
# except ValueError as e:
#     print(e)
# finally:
#     print("Program completed")


import datetime
import threading
import time
class employee:
    company_name = "ABC Technologies"
    def __init__(self,empid,emp_name,bsalary):
        self.empid=empid
        self.emp_name=emp_name

        if bsalary <0:
            raise ValueError("Invalid salary")
        self.__bsalary=bsalary

        self.joining_date=datetime.date.today()

    def display(self):
        print("Company:",self.company_name)
        print("Employee Id :",self.empid)
        print("Employee Name: ",self.emp_name)
        print("Basic Salary :",self.__bsalary)
        print("Finale Salary:",self.calculate_salary())
        print("Joining Date: ",self.joining_date)
        print("\n")

    def getsalary(self):
        return self.__bsalary

    def setsalary(self,bsalary):
        if bsalary > 0:
            self.__bsalary=bsalary
        else:
            print("Salary cannot be negative")

    def calculate_salary(self):
        hra=self.__bsalary*0.20
        da=self.__bsalary*0.10
        final_salary=self.__bsalary+hra+da
        return final_salary
    @classmethod
    def change_company_name(cls,new_name):
        cls.company_name=new_name

    @staticmethod
    def isvalid_id(id):
        if id > 0:
            return True
        else:
            return False

    
class manager(employee):
    def __init__(self,empid,emp_name,bsalary,dept):
        super().__init__(empid,emp_name,bsalary)
        self.dept=dept

    def display(self):
        super().display()
        print("Dept:",self.dept)

class department:
    def __init__(self):
        self.employees=[]

    def add_emp(self,employee):
        self.employees.append(employee)

    def display_emp(self):
        for emp in self.employees:
            emp.display()

    def pay_roll(self):
        for emp in self.employees:
            emp.display()
            time.sleep(1)



    
  
    
e1=employee(101,"Ram",10000)
e2=employee(102,"Sham",15000)

# e1.display()
# e2.display()

# print(e1.getsalary())

# e2.setsalary(2000)
# print(e2.getsalary())

# m1=manager(2001,"sam",5000,"IT")
# m1.display()

# try:
#     e4=employee(900,"trial",10000)
# except ValueError as e:
#     print(e)
# finally:
#     print("Program completed")
# employee.change_company_name("XYZ Company")
# print(employee.company_name)

# print(employee.isvalid_id(134))

# d1=department()
# d1.add_emp(e1)
# d1.display_emp()

# t1=threading.Thread(target=d1.pay_roll)
# t1.start()
# t1.join()
# print("Profgram completed")

e4=employee(employee.isvalid_id(1001),"Ram",100)
e5=employee(employee.isvalid_id(1002),"Sham",1500) 
# m1=manager(employee.isvalid_id2001,"sam",5000,"IT")

e4.display()


