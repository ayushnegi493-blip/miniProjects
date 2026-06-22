class Student:
    all_student=[]
    def __init__(self,name,rollno,marks):
        self.name=name
        self.rollno=rollno
        self.marks=marks

    def update_marks(self,marks):
        self.marks=marks

    def show_details(self):
        print("\n Student details")
        print(f"Name:{self.name}")
        print(f"Roll Number:{self.rollno}")
        print(f"Marks: {self.marks}")

    @classmethod
    def find_student_rollno(cls,roll):
        for student in cls.all_student:
            if student.rollno==roll:
                return student
        return None
        
    @classmethod
    def add_student(cls):
        name=input("Enter student name")
        rollno=input("Enter student roll number")
        marks=int(input("Enter student marks"))
        student=cls(name,rollno,marks)
        cls.all_student.append(student)

    @classmethod
    def update_student_marks(cls):
        roll=input("Enter roll number to update marks")
        student=cls.find_student_rollno(roll)
        if student:
            new_marks=int(input("Enter new marks"))
            student.update_marks(new_marks)
        else:
            print("NO student found") 

    @classmethod
    def show_all_students(cls):
        if not cls.all_student:
            print("NO student found")
            return 
        for student in cls.all_student:
            student.show_details()





def menu():
    while True:
        print("===Student management System===")
        print("1.Add Student")
        print("2.Update Marks")
        print("3.Show all Students")
        print("4.Exit")

        choice=input("Enter your choice(1-4)")
        if choice=='1':
            Student.add_student()
        elif choice=='2':
            Student.update_student_marks()
        elif choice=='3':
            Student.show_all_students()
        elif choice=='4':
            print("Exit from SMS! Good byee..")
            break
        else:
            print("Invalid Choice!Try Again")
if __name__=="__main__":
    menu()
    
        