# Student Management System (Python)

A **console-based Student Management System** built in **Python**.  
This system allows managing student records, searching students, updating GPAs, activating or deactivating enrollment, deleting records, and persisting data using JSON files.

---

## Features

- Add new **Students** with auto-generated IDs
- Display all registered students
- Search students by **Student ID**
- Search students by **Name**
- Update a student's **GPA**
- Activate or deactivate student enrollment
- Delete student records
- **Persistent storage** using JSON (`students.json`) ✅
- Automatically loads saved student records when the program starts
- Input validation for invalid menu choices, IDs, and GPA values

---

## OOP Concepts Used

- Classes & Objects (`Student`, `StudentManager`, `FileManager`)
- Encapsulation (student data managed through class methods)
- Class methods (`from_dict`) for recreating objects from JSON data
- Manager class (`StudentManager`) for handling all student operations
- Service class (`FileManager`) for file handling and data persistence
- Separation of concerns:
  - `Student` stores student information and behavior
  - `StudentManager` manages student records
  - `FileManager` handles saving and loading data
  - `main` manages the user interface
- Collections: `list` for storing student objects
- JSON serialization using dictionaries (`to_dict()`)

---

## Technologies Used

- Python 3
- Built-in `json` module
- Console input/output (`input`, `print`)
- File handling (`open`, `json.load`, `json.dump`)
- Object-Oriented Programming (OOP)

---

## How It Works

1. The program automatically loads student records from `students.json`.
2. The main menu provides the following options:
   1. Add Student
   2. Display Students
   3. Search Student by ID
   4. Search Student by Name
   5. Update GPA
   6. Activate Student
   7. Deactivate Student
   8. Delete Student
   9. Save & Exit

3. Every new student is assigned a unique **Student ID** automatically.
4. Students can be searched by either **Student ID** or **Name**.
5. A student's GPA can be updated while validating that it falls within the accepted range.
6. Students may be activated or deactivated to represent their enrollment status.
7. All changes are automatically saved to `students.json`.

---

## Usage

### Clone the repository

```bash
git clone https://github.com/John-0-6/Python-Student-Management-System.git
cd Student-Management-System-Python
```

---

### Run the program

```bash
python main.py
```

---

## File Structure

```text
Student-Management-System-Python/
│
├── main.py
├── Student.py
├── StudentManager.py
├── FileManager.py
└── students.json
```

---

## Menu Example

```text
===== STUDENT MANAGER =====

1. Add Student
2. Display Students
3. Search Student by ID
4. Search Student by Name
5. Update GPA
6. Activate Student
7. Deactivate Student
8. Delete Student
9. Save & Exit
```

---

## Example Output

```text
===== John's Info =====

ID: 1 | Name: John Doe | Course: BS Computer Engineering | Year: 3rd Year
GPA: 1.5 | Status: Enrolled.

John Doe's GPA updated successfully.
```

---

## Future Improvements

- Search students by course or year level
- Sort students by GPA, name, or student ID
- Validate duplicate student records
- Export student records to CSV
- Replace JSON storage with SQLite database
- Develop a graphical user interface using PyQt or Tkinter

---
