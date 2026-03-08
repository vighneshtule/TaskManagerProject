# Task Manager Application

Embark on an exciting journey to organize your daily tasks efficiently by allowing you to create, view, update, and delete them! This is a comprehensive console-based Task Manager Application that applies fundamental programming concepts to keep your day effectively structured!

## 🚀 Key Concepts Applied
- Object-Oriented Programming
- File Handling
- Modular Design
- Error Handling
- Data Structures
- Input/Output Filtering

## 🧰 Libraries/Frameworks Utilized
* Standard Libraries for Python (`json`, `os`, `re`)

## 📋 Features Overview
- **Main Menu Navigation**: Intuitive loop to manage task statuses fluidly.
- **Task Creation and Validation**: Strict regex string catching and empty filters ensuring standard compliance. 
- **Persistent Task Storage**: Your tasks are systematically logged directly to JSON via Python `open` logic natively maintaining states on program exits.
- **Dynamic Task Display**: Iterate effectively against a built-in formatting dictionary displaying active entries.
- **Task Modification and Deletion**: Change individual variables leaving unchanged pieces entirely separated natively!

## ⚙️ Running the Project
Move inside this dedicated directory:
```bash
cd task_manager_app
python main.py
```

## 📁 Storage Architecture Model
```text
/task_manager_app
 ┣ /data
 ┃  ┗ tasks.json         → Stores task data persistently
 ┣ /task_manager_app
 ┃  ┣ __init__.py        → Initializes the custom Python package
 ┃  ┣ task.py            → Defines the Task class
 ┃  ┣ file_handler.py    → Manages file I/O operations
 ┃  ┣ input_validator.py → Handles input validation logic
 ┣ main.py               → The main program CLI wrapper
```
