class Hobbies:

    def __init__(self,user1,user2):
        self.user1=user1
        self.user2=user2

    def get_common(self):
        """_summary_
        """
        try:
            print("---------------------------------------------------")
            print("HOBBIES OF USER 1 is : ",self.user1)
            print("---------------------------------------------------")
            print("HOBBIES OF USER 2 is : ",self.user2)
            u1 = set(self.user1)&set(self.user2)
            print("-----------------------------------------------------")
            print(f"COMMON HOBBIES ARE : {u1}") 
            print("--------------------------------------------------------")  

        except Exception as e:
            print(f"ERROR : {e}")    

        finally:
            print("ITS FINALL RESULT OF BOTH USER ")
            print("----------------------------------") 

def Aware_Fun():  
            print("""
--------------------------------------------
        🎯 Welcome to the Hobby Matcher 🎯

This program collects hobbies from two users and 
displays the common hobbies between them.

--------------------------------------------
""")            
while True:
    Aware_Fun()            
    u1 = input("User 1 enter your hobbies : ").strip().split()
    u2 = input("User 2 enter your hobbies : ").strip().split()           
    h = Hobbies(u1,u2)
    h.get_common()

    choice = input("Do you want to continue (yes/no) : ").strip().lower()
    if choice =="yes":
         continue
    elif choice =="no":
        print("----------------------------------------")
        print("✅ Thank you for using the Hobby Matcher!")
        print("We hope you found it helpful and enjoyable.")
        print("----------------------------------------")
        break
    else:
        print("\n-------------------------------")
        print("⚠️  Invalid input. Please try again.")
        print("-------------------------------\n")
        break



        


