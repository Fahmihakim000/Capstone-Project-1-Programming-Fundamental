# Patient Management System

A simple Hospital Patient Management System built using Python as part of the **Programming Fundamental – Module 1 Capstone Project** at Purwadhika.

## Project Description

This project is a simple console-based application designed to manage hospital patient data in Bahasa Indonesia. It allows users to register new patients, view and search patient records, update patient information, delete records, and manage consultation registration.

The application uses Python's built-in data structures and functions to demonstrate fundamental programming concepts.

## Features

The application provides the following features:

### 1. Patient Data Management
- Display all registered patient records.
- Search patient data by Medical Record ID.
- Search patient data by patient name.
- Search patient data by date of birth.
- Display patient statistics, including total registered patients and consultation status.

### 2. Patient Registration
- Register new patients.
- Validate patient name and date of birth.
- Prevent duplicate patient registration.
- Automatically generate a Medical Record ID.

### 3. Consultation Registration
- Register existing patients for doctor consultations.
- Generate a consultation queue number.
- Update the patient's latest consultation date.

### 4. Update Patient Data
- Update patient name.
- Update date of birth.
- Update latest consultation date.
- Update diagnosis.

### 5. Delete Patient Data
- Delete patient records by Medical Record ID.
- Delete all patient records with an additional confirmation step.

## Technologies Used

- **Programming Language:** Python
- **Standard Library:** `datetime`
- **Data Structure:** Python List
- **Programming Concepts:** Functions, loops, conditional statements, exception handling, and list methods.

## Data Structure

Patient records are stored in a Python list named `data_pasien`.

Each patient record consists of the following attributes:

| Index | Attribute | Description |
|---|---|---|
| 0 | Patient ID | Unique Medical Record ID |
| 1 | Name | Patient's full name |
| 2 | Date of Birth | Patient's birth date |
| 3 | Age | Patient's current age |
| 4 | Last Consultation | Date of the latest consultation |
| 5 | Diagnosis | Patient's diagnosis information |

## Limitations

- Patient data is stored temporarily in a Python list.
- Data changes are not permanently saved and will be lost when the program is closed.
- The application runs through a command-line interface (CLI).
- This project is intended for educational purposes and is not designed for actual hospital operations.

## Author

**Alwy Fahmi**

Programming Fundamental – Module 1 Capstone Project  
Purwadhika Data Science Bootcamp
