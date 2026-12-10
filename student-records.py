print("""
======= STUDENT RECORDS PERFORMANCE MANAGEMENT =======
\n""")

#Ask for the student name and ID. 
#students_ids is a set with the IDs already saved, could be a list, but the project ask for a unique value inside a set, and ID by rule has to be a unique information of a persson
def get_student_details(student_ids):
    name = input("Student full name: ")

    student_id = input("Student ID: ")
    #Ask again while the ID is already in the set (duplicate). The set doesn't accept a duplicate number by itself, but here we use a loop to inform with a print as well. 
    while student_id in student_ids:
        print("This ID already exist. Please enter a different ID.")
        student_id = input ("Student ID: ")
    return name, student_id

#Ask for one mark for each subject. Returns a list of marks
def get_subject_marks(subjects):
    #A list to store the marks
    marks = []
    # For each subject in the tuple, ask for its mark and add it to the list (same order as subjects)
    for subject in subjects: 
        mark = float(input("Mark for " + subject + "(0-100): "))
        #Ask again while the mark is outside 0-100
        while mark < 0 or mark > 100: 
            print("Invalid mark. It must be between 0 and 100.")
            mark = float(input("Mark for " + subject + "0-100: "))
            #Insert all the marks inside the list
        marks.append(mark)
    return marks


# Add up all the marks and sum them
def calculate_total(marks):
    return sum(marks)

# Average = total / number of marks
def calculate_average(marks):
    if len(marks) == 0: #no marks -> do not divide by zero
        return 0 
    return round(calculate_total(marks) / len(marks), 2) 

# Choose the grade from the average
def calculate_grade(average):
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60: 
        return "C"
    elif average >= 50: 
        return "D"
    elif average >= 40:
        return "E" 
    else: 
        return "F"

    
#Print one student's record (student is a dictionary)
def display_student_record(student, subjects):
    print("\nName: ", student ["name"])
    print("ID: ", student ["id"])
    # i = position; subjects and marks share the same order, so i matches each subject to its mark
    for i in range(len(subjects)):
        print(subjects[i],":", student["marks"][i])
    print("Total: ", student["total"])
    print("Average: ", student["average"])
    print("Grade: ", student["grade"])


#Print the class summary
def display_class_summary(records):
    # Check if there are any records; if not, show a message and stop
    if len(records) == 0: 
        print("No records yet.")
        return 

    averages = []
    for student in records: 
        averages.append(student["average"])

    print("\nNumber of students:", len(records))
    print("Highest average", max(averages))
    print("Lowest average", min(averages))
    print("Overall average", round(sum(averages) / len(averages), 2))

#-------------------------------------------------------------------------

records = []  # list of students dictionaries
student_ids = set()    #set of unique IDs 

#Subject names are entered once and stored in a tuple (They do not change)
subject1 = input("Name of subject 1: ")
subject2 = input("Name of subject 2: ")
subject3 = input("Name of subject 3: ")
subjects = (subject1, subject2, subject3)


# Start empty so the while loop can run; it will store the menu option the user chooses
option = ""
while option != "4":
    print("\n1. Add student")
    print("2. search student by ID")
    print("3. Class summary")
    print("4. Exit")
    option = input("Choose an option: ")

    if option == "1":
        # Call a function that asks for the student's details
        name, student_id = get_student_details(student_ids)
        # Call a function that asks for a mark for each subject
        marks = get_subject_marks(subjects)
        # Calculate the student's average
        average = calculate_average(marks)  

        #Dictionary with the student's information
        student = {
            "name": name,
            "id": student_id,
            "marks":marks,
            "total": calculate_total(marks),
            "average": average,
            "grade": calculate_grade(average),
        }
        records.append(student) # add to the list
        student_ids.add(student_id) #add to the set  
        display_student_record(student, subjects)   

    elif option == "2": 
        search_id = input("Enter the student ID: ")
        if search_id in student_ids: 
            for student in records: 
                if student["id"] == search_id: 
                    display_student_record(student, subjects)       

        else:
            print("Student record not found.")

    elif option == "3":
        display_class_summary(records)

    elif option == "4": 
        print("Goodbye!")


    else: 
        print("Invalid option." "Choose 1, 2, 3 or 4.")

    













