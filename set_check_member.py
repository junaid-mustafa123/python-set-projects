
from name_data import names_100
class Fast_Membership_check:


    def __init__(self,names):
        self.names=names

    def main_fun(self):
        try:
            self.clean_names=set(self.names)
            user = input("Enter your name : ")
            if user.isdigit():
                raise ValueError("""
-----------------------------------------
Please write name ! number is not valid
-----------------------------------------
""")
            elif user in self.clean_names:        
                print("--------------------------")
                print("Set is faster than list")
                print("--------------------------")
            else:
                    print("------------------------")
                    print("Username not found!")
                    print("But set checked it faster than list.")
                    print("--------------------------")

        except Exception as e:
            print("\n[ERROR] Something went wrong:")
            print("Details:", e) 




check = Fast_Membership_check(names_100)
check.main_fun()
         