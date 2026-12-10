# 🎓 Student Records Performance Management

A simple command-line program in Python to manage student marks: add students, calculate their totals, averages and grades, search by ID and see a class summary.

This was a college project from my first year in Computing at Dorset College Dublin. The main goal was to practise **Python data structures** (lists, dictionaries, sets and tuples) and the basics of programming: functions, variables, conditions and loops.

---

## ✨ Features

- **Add a student** with name, unique ID and a mark for each of the 3 subjects
- **Input validation:** IDs can't be repeated and marks must be between 0 and 100
- **Automatic calculations:** total, average and grade (A to F)
- **Search a student by ID** and show their full record
- **Class summary:** number of students, highest, lowest and overall average
- Simple text menu that runs until you choose to exit

---

## 🧱 Data Structures Used

| Structure | Where it's used | Why |
|---|---|---|
| **List** | `records`, `marks` | Keeps all students and each student's marks in order |
| **Dictionary** | each `student` | Groups a student's information with clear keys (`name`, `id`, `marks`, `average`...) |
| **Set** | `student_ids` | Stores unique IDs and checks for duplicates quickly |
| **Tuple** | `subjects` | Subject names are entered once and don't change |

---

## 📊 Grading Scale

| Average | Grade |
|---|---|
| 80 – 100 | A |
| 70 – 79 | B |
| 60 – 69 | C |
| 50 – 59 | D |
| 40 – 49 | E |
| 0 – 39 | F |

---

## 🚀 How to Run

You only need Python 3 installed. No extra libraries.

```bash
git clone https://github.com/<your-username>/student-records.git
cd student-records
python student_records.py
```

---

## 💻 Example

```
======= STUDENT RECORDS PERFORMANCE MANAGEMENT =======

Name of subject 1: Maths
Name of subject 2: Programming
Name of subject 3: Networks

1. Add student
2. Search student by ID
3. Class summary
4. Exit
Choose an option: 1
Student full name: Alex Demo
Student ID: 1001
Mark for Maths (0-100): 78
Mark for Programming (0-100): 85
Mark for Networks (0-100): 69

Name:  Alex Demo
ID:  1001
Maths : 78.0
Programming : 85.0
Networks : 69.0
Total:  232.0
Average:  77.33
Grade:  B
```

---

## 📚 What I Learned

- How to choose the right data structure for each job (list vs dictionary vs set vs tuple)
- Breaking a program into small, reusable **functions**
- Using **conditions** (`if / elif / else`) for the menu and the grading logic
- Using **loops**: `for` to go through subjects and students, `while` for the menu and to validate input
- Validating user input so the program doesn't accept wrong data
- Avoiding errors like dividing by zero

---

## 🔧 Future Improvements

- [ ] Handle non-numeric input without crashing (`try / except`)
- [ ] Save and load records from a file (CSV or JSON)
- [ ] Allow any number of subjects
- [ ] Edit and delete students

---

## 👤 Author

**Pedro Henrique Franca**
B.Sc. in Computing student, Dorset College Dublin
[LinkedIn](#)
