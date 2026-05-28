import os 
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt 

# ==========================================
# Global Variables
# ==========================================
student_list = [] 
course_enrollment_records = {} 


# LAB 1: Student Registration and Grade Evaluation
def student_registration_grade_evaluation(): 
    print("\n--- [Lab 1] Student Registration & Grade Evaluation ---") 
    name = input("Enter student name: ") 
    
    score = float(input("Enter exam score (0-100): ")) 
    if not (0 <= score <= 100): 
        print("Error: Score must be between 0 and 100.") 
        return 

    if score >= 90 and score <= 100: 
        grade = "A" 
        remark = "Excellent" 
    elif score >= 75: 
        grade = "B" 
        remark = "Very Good" 
    elif score >= 60: 
        grade = "C" 
        remark = "Good" 
    elif score >= 40: 
        grade = "D" 
        remark = "Average" 
    else: 
        grade = "F" 
        remark = "Needs Improvement" 

    print("\n--- Student Report ---") 
    print(f"Name: {name}") 
    print(f"Score: {score}") 
    print(f"Grade: {grade}") 
    print(f"Performance Remark: {remark}") 


# LAB 2: Course Enrollment Management System
def course_enrollment_management(): 
    print("\n--- [Lab 2] Course Enrollment Management System ---") 
    student_name = input("Enter student name for enrollment: ") 
    
    if student_name not in course_enrollment_records: 
        course_enrollment_records[student_name] = [] 
        
    courses = course_enrollment_records[student_name] 
    max_courses = 5 
    
    print(f"Enrolling courses for {student_name} (Max {max_courses} courses). Enter 'done' to finish.") 
    
    while True: 
        if len(courses) >= max_courses: 
            print("Maximum course limit reached for this student!") 
            break 
            
        course_name = input("Enter course name (or 'done' to finish): ") 
        if course_name.lower() == "done": 
            break 
        if not course_name: 
            print("Course name cannot be empty! Skipping...") 
            continue 
            
        credits_input = input("Enter credit value: ") 
        
        if not credits_input.isdigit(): 
            print("Invalid credit value! Skipping entry...") 
            continue 
            
        credits = int(credits_input) 
        if credits <= 0: 
            print("Credit must be positive! Skipping entry...") 
            continue 
            
        courses.append((course_name, credits)) 
        print(f"Course '{course_name}' with {credits} credits added.\n") 
        
    print(f"\n--- Enrollment Report for {student_name} ---") 
    for course, credit in courses: 
        print(f"Course: {course}, Credits: {credit}") 
    print("Total courses enrolled:", len(courses)) 


# LAB 3: Student Record Data Management (Lists, Dicts, Sets)
def student_record_management(): 
    print("\n--- [Lab 3] Student Record Data Management ---") 
    print("1. Add Student Records") 
    print("2. View Current Records & Event Analysis") 
    choice = input("Select an option: ") 
    
    if choice == "1": 
        student_list.append({"name": "Priya", "age": 20, "id": 105, "grades": [85, 90, 78]}) 
        student_list.append({"name": "Rahul", "age": 21, "id": 102, "grades": [72, 88, 91]}) 
        student_list.append({"name": "Anita", "age": 19, "id": 110, "grades": [95, 89, 92]}) 
        print(" student records added successfully!") 
        
    elif choice == "2": 
        if not student_list: 
            print("No records available. Add data first.") 
            return 
            
        print("\n--- Student Records ---") 
        for student in student_list: 
            print(f"Name: {student['name']} | Age: {student['age']} | ID: {student.get('id', 'N/A')} | Grades: {student['grades']}") 
        print("-" * 30) 
        
        # Set Operations for Events participation
        event_A = {"Priya", "Rahul", "Anita", "Kiran"} 
        event_B = {"Rahul", "Anita", "Sneha"} 
        
        print("\n== Event Participation Analysis ==") 
        print("Common Participants (Intersection):", event_A & event_B) 
        print("All Participants (Union):", event_A | event_B) 
        print("Only Event A Participants (Difference):", event_A - event_B) 
    else: 
        print("Invalid choice.") 


# LAB 4: Sorting and Searching of Student IDs (UNCHANGED)
def sorting_and_searching_ids(): 
    print("\n--- [Lab 4] Sorting and Searching of Student IDs ---") 
    
    if student_list: 
        local_ids = [student["id"] for student in student_list if "id" in student] 
    else: 
        local_ids = [105, 102, 110, 108, 101, 115] 
        
    print("Original IDs Matrix:", local_ids) 
    
    # Bubble Sort 
    bubble_sorted = list(local_ids) 
    n = len(bubble_sorted) 
    for i in range(n): 
        for j in range(0, n - i - 1): 
            if bubble_sorted[j] > bubble_sorted[j + 1]: 
                bubble_sorted[j], bubble_sorted[j + 1] = bubble_sorted[j + 1], bubble_sorted[j] 
    print("Sorted IDs (Bubble Sort):", bubble_sorted) 
    
    # Selection Sort
    selection_sorted = list(local_ids) 
    for i in range(n): 
        min_index = i 
        for j in range(i + 1, n): 
            if selection_sorted[j] < selection_sorted[min_index]: 
                min_index = j 
        selection_sorted[i], selection_sorted[min_index] = selection_sorted[min_index], selection_sorted[i] 
    print("Sorted IDs (Selection Sort):", selection_sorted) 
    
    target = int(input("\nEnter Student ID to search: ")) 
        
    # Linear Search
    found_idx_linear = -1 
    for i in range(len(bubble_sorted)): 
        if bubble_sorted[i] == target: 
            found_idx_linear = i 
            break 
            
    # Binary Search
    low, high = 0, len(bubble_sorted) - 1 
    found_idx_binary = -1 
    while low <= high: 
        mid = (low + high) // 2 
        if bubble_sorted[mid] == target: 
            found_idx_binary = mid 
            break 
        elif bubble_sorted[mid] < target: 
            low = mid + 1 
        else: 
            high = mid - 1 
            
    print(f"Linear Search: ID {target} " + (f"found at index {found_idx_linear}" if found_idx_linear != -1 else "not found")) 
    print(f"Binary Search: ID {target} " + (f"found at index {found_idx_binary}" if found_idx_binary != -1 else "not found")) 


# LAB 5: Student Fee Calculation using Functions
def calculate_fee(tuition_fee, hostel_fee=0, transportation_fee=0): 
    return tuition_fee + hostel_fee + transportation_fee 

def student_fee_calculation_dashboard(): 
    print("\n--- [Lab 5] Student Fee Calculation Interface ---") 
    
    tuition = float(input("Enter base tuition fee: ")) 
    
    has_hostel = input("Include hostel facilities? (y/n): ").lower() 
    hostel = float(input("Enter hostel fee structure: ")) if has_hostel == 'y' else 0 
    
    has_transport = input("Include transportation routes? (y/n): ").lower() 
    transport = float(input("Enter transport fee structure: ")) if has_transport == 'y' else 0 
    
    total = calculate_fee(tuition, hostel_fee=hostel, transportation_fee=transport) 
    print(f"\n>> Total Outstanding Fees: {total}/-") 


# LAB 6: File Handling for Student Academic Records (UNCHANGED)
def file_handling_records_management(): 
    print("\n--- [Lab 6] File Handling Management Utility ---") 
    filename = "student_records.txt" 
    
    print("1. Write student data into files") 
    print("2. Read and Generate Report") 
    choice = input("Enter your choice: ") 
    
    if choice == "1": 
        with open(filename, "w") as file: 
            file.write("ID, Name, Marks\n") 
            file.write("101, Arjun, 85\n") 
            file.write("102, Meera, 92\n") 
            file.write("103, Ravi, 76\n") 
            file.write("104, Anita, 89\n") 
        print("Student records written to file successfully.") 
        
    elif choice == "2": 
        with open(filename, "r") as file: 
            records = file.readlines() 
            
        print("\nReading stored records:") 
        for record in records: 
            print(record.strip()) 
            
        print("\nGenerating Report:") 
        total_students = 0 
        total_marks = 0 
        highest_marks = -1 
        top_student = "" 
        
        for record in records[1:]: 
            parts = record.strip().split(",") 
            if len(parts) < 3: 
                continue 
            name = parts[1].strip() 
            marks = int(parts[2].strip()) 
            
            total_students += 1 
            total_marks += marks 
            if marks > highest_marks: 
                highest_marks = marks 
                top_student = name 
                
        if total_students > 0: 
            print("Total Students:", total_students) 
            print("Average Marks:", total_marks / total_students) 
            print(f"Top Student: {top_student} with {highest_marks} marks") 
        else: 
            print("No records found in the file.") 


# ==========================================
# LAB 7: Directory Scanning with Exception Handling
# ==========================================

class MissingFileOrFolderError(Exception): 
    """Raised when a required file or folder is missing in the directory.""" 
    pass 

def directory_scanning_utility(): 
    print("\n--- [Lab 7] Directory Scanning Utility ---") 
    directory_path = input("Enter the directory path to scan: ") 
    
    try: 
        if not os.path.exists(directory_path): 
            raise FileNotFoundError(f"Invalid directory path: {directory_path}") 
            
        print(f"\nScanning directory: {directory_path}\n") 
        
        for root, dirs, files in os.walk(directory_path): 
            level = root.replace(directory_path, "").count(os.sep) 
            indent = " " * 4 * level 
            print(f"{indent}{os.path.basename(root)}/") 
            
            sub_indent = " " * 4 * (level + 1) 
            for f in files: 
                print(f"{sub_indent}{f}") 
                
            if not files and not dirs: 
                raise MissingFileOrFolderError(f"Empty folder detected: {root}") 
                
    except FileNotFoundError as e: 
        print(f"Error: {e}") 
    except MissingFileOrFolderError as e: 
        print(f"Custom Error: {e}") 
    except Exception as e: 
        print(f"Unexpected Error: {e}") 


# LAB 8: Student Performance Analysis
def student_performance_analytics(): 
    print("\n--- [Lab 8] Student Performance Analytics ---") 
    filename = "student_performance.csv" 
    
    if not os.path.exists(filename):
        print(f"Creating sample '{filename}'...")
        data = {
            "Name": ["Priya", "Rahul", "Anita", "Kiran"],
            "Math": [88, 72, 95, 60],
            "Science": [92, 85, 89, 70],
            "English": [80, 90, 92, 65]
        }
        pd.DataFrame(data).to_csv(filename, index=False)
        
    try: 
        df = pd.read_csv(filename) 
        print("\n--- Raw Data ---") 
        print(df.head()) 
        
        print("\n--- Statistical Summary ---") 
        print(df.describe()) 
        
        scores = df[["Math", "Science", "English"]].to_numpy() 
        mean_scores = np.mean(scores, axis=0) 
        median_scores = np.median(scores, axis=0) 
        std_dev_scores = np.std(scores, axis=0) 
        
        print("\n--- NumPy Analysis ---") 
        print(f"Mean Scores (Math, Science, English): {mean_scores}") 
        print(f"Median Scores (Math, Science, English): {median_scores}") 
        print(f"Standard Deviation (Math, Science, English): {std_dev_scores}") 
        
        top_math = df.loc[df["Math"].idxmax(), "Name"] 
        top_science = df.loc[df["Science"].idxmax(), "Name"] 
        top_english = df.loc[df["English"].idxmax(), "Name"] 
        
        print("\n--- Top Performers ---") 
        print(f"Math: {top_math}") 
        print(f"Science: {top_science}") 
        print(f"English: {top_english}") 
        
        # Plotting the data
        subjects = ["Math", "Science", "English"] 
        plt.bar(subjects, mean_scores, color=["blue", "green", "orange"]) 
        plt.title("Average Scores per Subject") 
        plt.xlabel("Subjects") 
        plt.ylabel("Average Score") 
        plt.show() 
        
        df.plot(x="Name", y=["Math", "Science", "English"], kind="bar") 
        plt.title("Student Performance Comparison") 
        plt.ylabel("Scores") 
        plt.show() 
        
    except FileNotFoundError: 
        print(f"Error: The CSV file '{filename}' was not found. Please check the file path.") 
    except Exception as e: 
        print(f"Unexpected Error: {e}") 


# MAIN INTERFACE (LAB 9 / 10 Integration)
def main(): 
    while True: 
        print("\n==================================================") 
        print("  SMART CAMPUS INFORMATION SYSTEM DASHBOARD  ") 
        print("====================================================") 
        print("1. Student Registration & Grade Evaluation (Lab 1)") 
        print("2. Course Enrollment Management System (Lab 2)") 
        print("3. Student Record Data Management (Lab 3)") 
        print("4. Sorting and Searching of Student IDs (Lab 4)") 
        print("5. Student Fee Calculation using Functions (Lab 5)") 
        print("6. File Handling for Academic Records (Lab 6)") 
        print("7. Directory Scanning Utility (Lab 7)") 
        print("8. Student Performance Analytics (Lab 8)") 
        print("9. Exit System Application Framework") 
        print("===================================================") 
        
        choice = input("Select an option (1-9): ") 
        
        if choice == "1": 
            student_registration_grade_evaluation() 
        elif choice == "2": 
            course_enrollment_management() 
        elif choice == "3": 
            student_record_management() 
        elif choice == "4": 
            sorting_and_searching_ids() 
        elif choice == "5": 
            student_fee_calculation_dashboard() 
        elif choice == "6": 
            file_handling_records_management() 
        elif choice == "7": 
            directory_scanning_utility() 
        elif choice == "8": 
            student_performance_analytics() 
        elif choice == "9": 
            print("\nExiting the Smart Campus Information System. Goodbye!") 
            break 
        else: 
            print("Invalid choice. Please choose between 1 and 9.") 


if __name__ == "__main__":
    main()