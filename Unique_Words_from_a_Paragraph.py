class Unique_Paragraph:
    def __init__(self,para):
        self.para=para
        self.new=None
    def split_para(self):
        """Function 1: This function splits the paragraph into a list of strings."""
        try:
            self.new=self.para.split()
            print(self.new)
        except Exception as e:
            print("\n[ERROR] Something went wrong:")
            print("Details:", e) 
        finally:
            print("\n-------------------------------")
            print("✅ Paragraph has been successfully split.")
            print("-------------------------------\n")

    def get_unique(self):
        """Function 2: This function will return only unique words."""
        try:
            unique_words= set(self.new)
            print(unique_words)
            print("------------------------------------------------------")
            print(f"The length of unique words is : {len(unique_words)}")
            print("------------------------------------------------------")

        except Exception as e:
            print("\n[ERROR] Something went wrong:")
            print("Details:", e) 
        finally:
            print("\n----------------------------------------")
            print("📝 Paragraph after extracting unique words:")
            print("----------------------------------------\n")
            

par = "Python is fun. Python is easy to learn. Learning Python can be fun and easy."
p = Unique_Paragraph(par)
while True:
    print("""
---------- PARAGRAPH MENU ----------
        1. Split Paragraph
        2. Get Unique Words
------------------------------------
""")
    try:
        choice = int(input("🔹 Please select an option (1 or 2): "))
        if choice ==1:
            print(p.split_para.__doc__)
            p.split_para()
        elif choice ==2:
            print(p.get_unique.__doc__)
            p.get_unique()            
        else:
            print("\n-------------------------------")
            print("⚠️  Invalid input. Please try again.")
            print("-------------------------------\n")
    except ValueError as e:
        print("\n[ERROR] Something went wrong:")
        print("Details:", e)
    again = input("🔁 Do you want to continue? (yes/no): ").strip().lower()
    if again =="yes":
        continue
    elif again =="no":
        print("\n----------------------------------------")
        print("✅ Thank you! We hope this was helpful.")
        print("----------------------------------------\n")
        break
    else:
        print("\n-------------------------------")
        print("⚠️  Invalid input. Please try again.")
        print("-------------------------------\n")
        break
