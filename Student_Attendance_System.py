
class Checking_absent:
    def __init__(self,all_students,present_students):
        self.all_student = all_students
        self.present_students = present_students
        
    def check_absent(self):
        try:
            print("=====================================================")
            print(f"TOTALL STUDENS ARE : {self.all_student}")
            print("======================================================")
            print(f"PRESENT STUDENTS ARE : {self.present_students}")
            print("======================================================")
            new = self.all_student.difference(self.present_students)
            print(f"SET OF ABSENT STUDENTS IS : {new}")
            print("======================================================")
        except Exception as e :
            print(f"ERROR : {e}")

        finally:
            print("-----------------------------")
            print("Program has been complete")
            print("-----------------------------")
all_students = {"Ali", "Sara", "Bilal", "Zoya"}
present_students = {"Ali", "Zoya"}
s1 = Checking_absent(all_students,present_students)
s1.check_absent()

