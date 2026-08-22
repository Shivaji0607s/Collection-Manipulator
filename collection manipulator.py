students_tuple = ()
students_dict = {}
students_set = set()
students_list = []

#============================================================================        
while True:

#This is for adding a student:
    
        print("Welcome to the Student data Organizer!")

        print("""
        Select an option from the menu below:
        1. Add student
        2. Display all students
        3. Update student information
        4. Delete student
        5. Display subject offered
        6. Exit""")

        user_input = int(input("Enter your choice (1-6): "))


        if user_input == 1:

            print("\n--- You have selected to add a student. ---")
            student_id = int(input("Enter the student's ID: "))
            name = input("Enter the student's name: ")
            age = int(input("Enter the student's age: "))
            dob= input("Enter the student's date of birth (YYYY-MM-DD): ")
            grade = input("Enter the student's grade: ")
            subject = input("Enter the student's subject: ")

            student = {
                "id": student_id,
                "name": name,
                "age": age,
                "dob": dob,
                "grade": grade,
                "subject": subject
            }

            print(f"Student {name} has been added successfully.")

            #tuple
            students_tuple = (student_id,dob)

            #set
            students_set.add(subject)

            #dict
            students_dict[name] = student

            #list
            students_list.append(student)

#============================================================================        
#This is for displaying students record :
        elif user_input == 2:
             print("\n--- All Student Records ---")
        
             if not students_list:
                print("......No student records found.......")
             else:
                for student in students_list:
                    student_id = student["id"]
                    dob = student["dob"]
                    
                    # f-string formatting
                    print(f"""
        Student ID : {student_id}
        Name       : {student['name']}
        Age        : {student['age']}
        Grade      : {student['grade']}
        Subjects   : {student['subject']}
        DOB        : {dob}
    """)

#============================================================================ 
# #This is for updating a student:         
        elif user_input == 3:
            print("\n--- Update Student Information ---")
            sid = int(input("Enter student ID to update: "))
            
            for student in students_list:
                # Checking against the first element of our identity tuple (student_id)
                if student in students_list and student["id"] == sid:
                    print("1. Update Age")
                    print("2. Update Subjects")
                    choice = int(input("Choose option: "))
                    
                    if choice == 1:
                        student["age"] = int(input("Enter new age: "))
                        print("Age updated successfully.")
                        
                    elif choice == 2:
                        new_subjects = input("Enter new subjects (comma-separated): ")
                        subjects_list = [s.strip() for s in new_subjects.split(",")]   #Aiml , python, maths  
                        student["subjects"] = subjects_list
                        students_set.update(subjects_list)
                        print("Subjects updated successfully.")
                else:
                    print(".......Student ID not found......")

#============================================================================ 
#This is for deleting a student:
        elif user_input == 4:
                    print("\n--- Delete Student Information ---") 
                    sid = int(input("Enter student ID to delete: "))

                    for student in students_list:
                         if student["id"] == sid:
                              del student["id"]
                              print("Student record deleted successfully:")

#============================================================================  
#This is for displaying all subjects offered to student:
        elif user_input == 5:
             print("\n--- All Subjects offered ---")       
             for subject in students_set:
                  print(subject)       

#============================================================================ 
#This is for exiting from Student data Organizer! Program:
        elif user_input == 6:
                     print("\n--- You Exited from the Student data Organizer: ---") 
                     break          

        else:
             print("invalid choice........")
    
