# University Assessment Grading System

A comprehensive Python-based system for managing university course assessments, student records, and grade calculations.

## Program Output

![Home Page](assets/home-page.png)

![Page 1](assets/page1.png)

![Page 2](assets/page2.png)

![Page 3](assets/page3.png)

## 🚀 Features

### 🔐 Authentication System

- Secure login with username and password verification
- Multiple user accounts support
- Session management with time display

### 📚 Course Management

- Add, update, and delete course records
- Course code and description management
- Support for multiple courses simultaneously

### 📝 Assessment Management

- Create and manage different types of assessments (Tests, Coursework, Assignments, etc.)
- Set maximum marks and weightage for each assessment
- Flexible assessment configuration per course

### 👨‍🎓 Student Management

- Student enrollment per course
- Student ID and name management
- Bulk student record operations

### 📊 Grade Calculation & Results

- Automated final grade calculation based on assessment weightages
- GPA calculation and grade assignment
- Multiple sorting options (by ID, name, marks high-to-low, marks low-to-high)
- Comprehensive results display with detailed breakdown

### 📁 File Management

- Upload and process marks from external files
- Support for CSV-style data import
- Automatic file validation and error handling

## 🗂️ File Structure

```
UniversityAssessmentGradingSystem/
├── main.py                    # Main application file
├── login.txt                  # User authentication data
├── course.txt                 # Course information
├── assess.txt                 # Assessment configurations
├── studRec.txt               # Student records
├── marksFile.txt             # Marks file references
├── MECHANICS_2022JAN.txt     # Sample marks data
├── P.CHEM.txt                # Sample marks data
├── P2.L8ASSIGN.txt           # Sample marks data
└── README.md                 # This file
```

## 📋 Data Format

### Login Data (`login.txt`)

```
USERNAME|PASSWORD
LING KS|12345
WINNEE|03030
```

### Course Data (`course.txt`)

```
COURSE_CODE|COURSE_DESCRIPTION
FHSC1114|PHYSICAL CHEMISTRY
FHCT1024|PROGRAMMING CONCEPTS AND DESIGN
```

### Assessment Data (`assess.txt`)

```
COURSE_CODE|ASSESSMENT_TYPE|MAX_MARKS|WEIGHTAGE
FHSC1114|T1|45|0.15
FHSC1114|T2|45|0.15
FHSC1114|CW|20|0.20
```

### Student Records (`studRec.txt`)

```
COURSE_CODE|STUDENT_ID|STUDENT_NAME
FHSC1114|2200012|John Anthony
FHSC1114|2200011|Jamie Crossby
```

### Marks Data (Sample: `MECHANICS_2022JAN.txt`)

```
COURSE_CODE, Student Name, T1(50/0.15), T2(50/0.15), CW(50/0.20), FE(100/0.50)
2200012,John Anthony,45,45,48,84
2200011,Jamie Crossby,45,23,33,76
```

## 🛠️ Installation & Setup

### Prerequisites

- Python 3.x
- No additional dependencies required (uses only built-in modules)

### Installation

1. Clone or download the repository
2. Ensure all `.txt` files are in the same directory as `main.py`
3. Run the application:
   ```bash
   python main.py
   ```

## 🎯 Usage

### 1. Login

- Enter your username and password when prompted
- The system will validate credentials against `login.txt`

### 2. Main Menu Options

- **System Setup Menu**: Configure courses, assessments, and students
- **Upload File for Marks**: Import marks from external files
- **View Student Results**: Display calculated grades and results

### 3. System Setup

- **Course Maintenance**: Add, update, or delete courses
- **Assessment Maintenance**: Configure assessments for specific courses
- **Student Maintenance**: Manage student enrollments

### 4. Results Viewing

- View comprehensive student results
- Sort by various criteria
- See detailed grade breakdowns and GPA calculations

## 🔧 Technical Details

### Core Functions

- `openFile()`: Reads data from text files
- `writeFile()`: Updates existing files
- `syncFile()`: Appends new records to files
- `getMarks()`: Calculates final marks based on weightages
- `resultSort()`: Sorts results by various criteria

### Data Validation

- Input validation for all user entries
- Float number validation for marks
- Duplicate record prevention
- File existence checks

### Error Handling

- Comprehensive error messages
- Graceful handling of invalid inputs
- File operation error management

## 📊 Sample Data

The system comes with sample data for demonstration:

- **4 Courses**: Physical Chemistry, Programming Concepts, Management, Mechanics
- **Multiple Assessments**: Tests, Coursework, Assignments, Projects
- **10 Students**: Sample student records across all courses
- **Marks Data**: Complete marks files for grade calculation examples

## 🔒 Security Features

- Password-protected access
- Username-password matching validation
- Secure file operations
- Input sanitization

## 🎨 User Interface

- Clean command-line interface
- Consistent formatting with separators and borders
- Clear menu navigation
- Real-time time display
- Intuitive option selection

## 📈 Grade Calculation

The system automatically calculates:

- **Final Marks**: Based on assessment weightages
- **Letter Grades**: A, B, C, D, F based on standard university scale
- **GPA**: Grade Point Average calculation
- **Rankings**: Student performance rankings

**Note**: This system is designed for educational use and demonstrates comprehensive file-based data management with Python.
