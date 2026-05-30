print("====SMART CAMPUS INFORMATION SYSTEM APPLICATION====")
print("1.Student Registration and Grade Evaluation ")
print("2.Course Enrollment Management System")
print("3.Student Record Data Management using Data Structures")
print("4.Sorting and Searching Student IDs")
print("5.Student Fee Calculation using Functions")
print("6.File Handling for Student Academic Records")
print("7.Directory Scanning with exception handling")
print("8.Student performance analysis using Numpy,Pandas,Malplotlib")
choice=int(input("Enter your choice:"))


if(choice==1):
  print("=====Student Registration and Grade Evaluation=====")
  # Step 1: Input collection
  student_name = input("Enter student name: ") 
  score = float(input("Enter exam score (0-100): "))
  # Step 2: Grade evaluation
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
  # Step 3: Output display
  print("\n--- Student Report ---")
  print("Name:", student_name)
  print("Score:", score)
  print("Grade:", grade)
  print("Performance Remark:", remark)
  
  
elif (choice==2):  
  print("=====Course Enrollment Management System=====")
# Step 1: Input collection with loop
  courses = [] # list to store (course_name, credits)
  max_courses = 5
  print("=== Course Enrollment System ===")
  while True:
    if len(courses) >= max_courses:
      print("Maximum course limit reached!")
      break
    course_name = input("Enter course name (or 'done' to finish): ")
    if course_name.lower() == "done":
      break
    credits = input("Enter credit value: ")
  # Step 2: Validation using if-elif-else
    if not credits.isdigit():
      print("Invalid credit value! Skipping entry...")
      continue
    credits = int(credits)
    if credits <= 0:
      print("Credit must be positive! Skipping entry...")
      continue # Valid entry → add to list
    courses.append((course_name, credits))
    print(f"Course '{course_name}' with {credits} credits added.\n")
  # Step 3: Output display
  print("\n--- Enrollment Report ---")
  for course, credit in courses:
      print(f"Course: {course}, Credits: {credit}")
  print("Total courses enrolled:", len(courses))


if (choice ==3):
  print("=====Student Record Data Management using Data Structures=====")
  # Step 1: Input Collection
  students = []
  # Add student records (list of dictionaries)
  students.append({"name": "Priya", "age": 20, "grades": [85, 90, 78]})
  students.append({"name": "Rahul", "age": 21, "grades": [72, 88, 91]})
  students.append({"name": "Anita", "age": 19, "grades": [95, 89, 92]})
  # Step 2: Record Management with Lists and Dictionaries
  print("=== Student Records ===")
  for student in students:
    print("Name:", student["name"])
    print("Age:", student["age"])
    print("Grades:", student["grades"])
    print("-----------------------")
  # Step 3: Event Participation Analysis using Sets
  event_A = {"Priya", "Rahul", "Anita", "Kiran"}
  event_B = {"Rahul", "Anita", "Sneha"}
  # Common participants
  common_participants = event_A & event_B
  # All participants
  all_participants = event_A | event_B
  # Only Event A participants
  only_event_A = event_A - event_B
  # Step 4: Output Display
  print("\n=== Event Participation Analysis ===")
  print("Common Participants:", common_participants)
  print("All Participants:", all_participants)
  print("Only Event A Participants:", only_event_A)


elif choice==4:
  print("=====Sorting and Searching Student IDs=====")
  # Step 1: Store Student IDs
  student_ids = [105, 102, 110, 108, 101, 115]
  print("Original IDs:", student_ids)
  # Step 2: Bubble Sort
  n = len(student_ids)
  for i in range(n):
    for j in range(0, n-i-1):
      if student_ids[j] > student_ids[j+1]:
        temp = student_ids[j]
        student_ids[j] = student_ids[j+1]
        student_ids[j+1] = temp
  print("Sorted IDs (Bubble Sort):", student_ids)
  # Step 3: Selection Sort
  student_ids2 = [105, 102, 110, 108, 101, 115]
  n = len(student_ids2)
  for i in range(n):
    min_index = i
    for j in range(i+1, n):
      if student_ids2[j] < student_ids2[min_index]:
        min_index = j
        temp = student_ids2[i]
        student_ids2[i] = student_ids2[min_index]
        student_ids2[min_index] = temp
  print("Sorted IDs (Selection Sort):", student_ids2)
  # Step 4: Linear Search
  target = int(input("Enter student ID:"))
  found_index = -1
  for i in range(len(student_ids)):
    if student_ids[i] == target:
          found_index = i
          break
  if found_index != -1:
    print("Linear Search: ID", target, "found at index", found_index)
  else:
    print("Linear Search: ID not found")
  # Step 5: Binary Search
  low = 0
  high = len(student_ids) - 1
  found_index = -1
  while low <= high:
      mid = (low + high) // 2
      if student_ids[mid] == target:
        found_index = mid
        break
      elif student_ids[mid] < target:
        low = mid + 1
      else:
        high = mid - 1
  if found_index != -1:
    print("Binary Search: ID", target, "found at index", found_index)
  else:
    print("Binary Search: ID not found")


elif(choice==5):
  print("=====Student Fee Calculation using Functions=====") 
  # Function to calculate total fee
  def calculate_fee(tuition_fee, hostel_fee=0, transportation_fee=0):
    total_fee = tuition_fee + hostel_fee + transportation_fee
    return total_fee
  # Example usage
  # Case 1: Only tuition fee
  select=int(input("Enter choice(1.only tution fees 2. tution and hostel 3. tution, hostel and transportation):"))
  if select==1:
    tuition =int(input("enter tution fees:"))
    total1 = calculate_fee(tuition)
    print("Total Fee (Tuition only):", total1)
  # Case 2: Tuition + Hostel tuition = 50000
  elif select==2:
    tuition =int(input("enter tution fees:"))
    hostel =int(input("enter hostel fees:"))
    total2 = calculate_fee(tuition, hostel_fee=hostel)
    print("Total Fee (Tuition + Hostel):", total2)
  # Case 3: Tuition + Hostel + Transportation
  else:
    tuition = int(input("enter tution fees:"))
    hostel = int(input("enter hostel fees:"))
    transport =int(input("enter transportation fees:"))
    total3 = calculate_fee(tuition, hostel_fee=hostel, transportation_fee=transport)
    print("Total Fee (Tuition + Hostel + Transport):", total3)

elif(choice==6):
  print("=====File Handling for Student Academic Records=====") 
  # Step 1: Write student details to a file
  with open("student_records.txt", "w") as file:
    file.write("ID,Name,Marks\n")
    file.write("101,Arjun,85\n")
    file.write("102,Meera,92\n")
    file.write("103,Ravi,76\n")
    file.write("104,Anita,89\n")
  print("Student records written to file successfully.")
  # Step 2: Read stored records from the file
  print("\nReading stored records:")
  with open("student_records.txt", "r") as file:
    records = file.readlines()
    for record in records:
      print(record.strip())
  # Step 3: Process stored data to generate a simple report
  print("\nGenerating Report:")
  total_students = 0
  total_marks = 0
  highest_marks = -1
  top_student = ""
  # Skip header line
  for record in records[1:]:
    parts = record.strip().split(",")
    student_id = parts[0]
    name = parts[1]
    marks = int(parts[2])
    total_students += 1
    total_marks += marks
    if marks > highest_marks:
      highest_marks = marks
      top_student = name
  average_marks = total_marks / total_students
  print("Total Students:", total_students)
  print("Average Marks:", average_marks)
  print("Top Student:", top_student, "with", highest_marks, "marks")


elif (choice==7):
  print("=====7.Directory Scanning with exception handling=====")
  import os
  # User-defined exception
  class MissingFileOrFolderError(Exception):
    """Raised when a required file or folder is missing in the directory."""
    pass
  def scan_directory(path):
    try:
  # Check if the path exists
      if not os.path.exists(path):
        raise FileNotFoundError(f"Invalid directory path: {path}")
      print(f"\nScanning directory: {path}\n")
  # Walk through the directory structure
      for root, dirs, files in os.walk(path):
        level = root.replace(path, "").count(os.sep)
        indent = " " * 4 * level
        print(f"{indent}{os.path.basename(root)}/")
        sub_indent = " " * 4 * (level + 1)
        for f in files:
          print(f"{sub_indent}{f}")
  # Example: Raise user-defined exception if no files found in a folder
        if not files and not dirs:
          raise MissingFileOrFolderError(f"Empty folder detected: {root}")
    except FileNotFoundError as e:
      print(f"Error: {e}")
    except MissingFileOrFolderError as e:
      print(f"Custom Error: {e}")
    except Exception as e:
      print(f"Unexpected Error: {e}")
  # Example usage
  if __name__ == "__main__":
    directory_path = input("Enter the directory path to scan: ")
    scan_directory(directory_path)

elif (choice==8):
  print("=====8.student performance analysis using Numpy,Pandas,Malplotlib=====")
  
  import numpy as np
  import pandas as pd
  import matplotlib.pyplot as plt
  # Load student performance data from CSV
  # Example CSV columns: Name, Math, Science, English
  try:
    df = pd.read_csv("student_performance.csv")
    print("\n--- Raw Data ---")
    print(df.head())
    # Statistical summaries using Pandas
    print("\n--- Statistical Summary ---")
    print(df.describe())
    # Convert to NumPy array for numerical operations
    scores = df[["Math", "Science", "English"]].to_numpy()
    # Compute mean, median, and standard deviation using NumPy
    mean_scores = np.mean(scores, axis=0)
    median_scores = np.median(scores, axis=0)
    std_dev_scores = np.std(scores, axis=0)
    print("\n--- NumPy Analysis ---")
    print(f"Mean Scores (Math, Science, English): {mean_scores}")
    print(f"Median Scores (Math, Science, English): {median_scores}")
    print(f"Standard Deviation (Math, Science, English): {std_dev_scores}")
    # Basic Data Analysis
    # Find top performer in each subject
    top_math = df.loc[df["Math"].idxmax(), "Name"]
    top_science = df.loc[df["Science"].idxmax(), "Name"]
    top_english = df.loc[df["English"].idxmax(), "Name"]
    print("\n--- Top Performers ---")
    print(f"Math: {top_math}")
    print(f"Science: {top_science}")
    print(f"English: {top_english}")
    # Visualization: Average scores per subject
    subjects = ["Math", "Science", "English"]
    plt.bar(subjects, mean_scores, color=["blue", "green", "orange"])
    plt.title("Average Scores per Subject")
    plt.xlabel("Subjects")
    plt.ylabel("Average Score")
    plt.show()
    # Visualization: Student-wise performance
    df.plot(x="Name", y=["Math", "Science", "English"], kind="bar")
    plt.title("Student Performance Comparison")
    plt.ylabel("Scores")
    plt.show()
  except FileNotFoundError:
    print("Error: The CSV file was not found. Please check the file path.")
  except Exception as e:
    print(f"Unexpected Error: {e}")


