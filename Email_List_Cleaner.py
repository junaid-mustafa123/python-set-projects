

class Remove_Duplicates:

    def __init__(self,emails):
        self.emails=emails

    def welcome_message(self):
          print("""
-------------------------------------------                
👋 Welcome to the Email Cleaner Program!
-------------------------------------------                
📧 This tool is designed to help you manage and clean your email lists by detecting and removing duplicate entries.
✅ It uses list-to-set conversion to ensure only unique email addresses are kept.

Developed by: Junaid Mustafa 💻

Let's get started! 🚀
""")
    
    def show_email(self):
        try:
             return self.emails
        except Exception as e : 
                print("\n[ERROR] Something went wrong:")
                print("Details:", e)    

    def remove_dup_emails(self):
        try:
              return list(set(self.emails))        
        except Exception as e : 
                print("\n[ERROR] Something went wrong:")
                print("Details:", e) 
                
    def show_menu(self):         
             print("""
========== MENU ==========
1. Show Emails with Duplicates
2. Clean Emails (Remove Duplicates)
3. Perform Both Actions
===========================
""")                 
        
emails = [
    "junaid@gmail.com",
    "jawad@gmail.com",
    "ali@yahoo.com",
    "fatima@hotmail.com",
    "junaid@gmail.com",
    "zara@gmail.com",
    "ali@yahoo.com",
    "hamza@gmail.com",
    "jawad@gmail.com",
    "fatima@hotmail.com"
]
duplicates = Remove_Duplicates(emails)
duplicates.welcome_message()
while True:
      duplicates.show_menu()
      choice = int(input("Select an option on your choice from (1 TO 3) : "))
      if choice <1 or choice >3:
            raise ValueError("❌ Invalid option! Please choose between 1 to 3.")
      if choice ==1:
            fun1=duplicates.show_email()
            print("----------------------------")
            print(f"Emails with duplicates :")
            print("----------------------------")
            for i in fun1:
                print(i)
      elif choice ==2:
            fun2=duplicates.remove_dup_emails()
            print("----------------------------")
            print(f"Emails without duplicets :")
            print("----------------------------")
            for i in fun2:
                  print(i)
      elif choice ==3:
            fun1=duplicates.show_email()
            print("------------------------")
            print(f"Emails Before clean  :")
            print("--------------------------")
            for i in fun1:
                  print(i)
            fun2=duplicates.remove_dup_emails()
            print("--------------------------")
            print(f"Emails After clean  :")
            print("--------------------------")
            print("----------------------------")
            for i in fun2:
                  print(i)


      else:
            print("--------------------------------------------------")
            print("❌  Invalid option! Please choose correct input ")
            print("----------------------------------------------------")

      again = input("Do you want to continue (yes/no) : ").strip().lower()
      if again =="yes":
            continue
      elif again =="no":
            print("\n-------------------------------------------")
            print("✅ Thank you for using the Email Cleaner Program!")
            print("📧 We hope this tool helped you remove duplicate emails efficiently.")
            print("🔁 Come back anytime to manage your email lists.")
            print("Developed by: Junaid Mustafa 💻")
            print("-------------------------------------------\n")
            break
      else:
            print("---------------------------------------------------")
            print("❌ Invalid option! please choose correct input")
            print("---------------------------------------------------")
1