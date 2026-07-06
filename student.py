students={}
def calculate_grade (avg):
     if avg>=90:
         return "A+"
     elif avg>=80:
         return "A"
     elif avg>=70:
         return "B"
     elif avg>=60:
         return "C"
     elif avg>=50:
         return "D"
     else:
         return"F"
def add_student():
     roll=input("enter roll number:")
     if roll in students:
        print("student already exist!")
        return
     name=input("enter student name:") 
     marks=[]
     for i in range(3):
          mark=float(input(f"enter marks of subject {i+1}:"))
          marks.append(marks)
     total=sum(marks)
     average=total/len(marks)
     grade=calculate_grade(average)
     students[roll]={
            "name":name,
            "marks":marks,
            "total":total,
            "average":average,
            "grade":grade

        }
     print("student record added succesfully!")
def search_student():
     roll=input("enter roll number to search:")
     if roll in students:
         s=student[roll]
         print("\n print student details")
         print("____________________")
         print("roll number:",roll)
         print("name :",s["name"])
         print("total :",s["total"])
         print("average :",round(s["average"],2))
         print("grade :",s["grade"])
     else:
           print("student not found!")
def display_students():
      if not students:
          print("no students records found")
          return
      print("\n all student records")
      print("_"*60)
      for roll ,s in students, items():
         print("roll number:",roll)
         print("name :",s["name"])
         print("total :",s["total"])
         print("average :",round(s["average"],2))
         print("grade :",s["grade"])   
         print("_"*60)
 # main menu()
while True:
     print("\n=======student record management system=======")
     print("1.add student record")
     print("2.search student details")
     print("3.display all student records")
     print("4.exit")
     choice=input("enter your choice:")
     if choice=="1":
        add_student()
     elif choice=="2":
         search_student()
     elif choice=="3":
         display_students()   
     elif choice=="4":
         print("thank you")
         break
     else:
         print("invalid choice ! please try again")
         




















     
     





















         













            
                           
