# Terminal-Based Study Assistant

## Project Description

A Python-based terminal application designed to help students organize their study activities, maintain notes, manage tasks, and track learning progress.

## Features

- Add and view study notes.
- Create study tasks.
- View pending tasks.
- Mark tasks as completed.
- Track study task completion.
- Automatically save information using JSON.
- Handle invalid menu choices and input errors.

## Technologies Used

- Python
- JSON
- File Handling
- Lists and Dictionaries
- Functions
- Exception Handling

## How to Run

1. Install Python 3.
2. Clone or download the project.
3. Open the project folder in VS Code.
4. Run:

   `python main.py`

## Limitations

1. **No AI Integration:** The application does not use an LLM to answer questions or generate summaries.
2. **Terminal Only:** There is no graphical user interface or web interface.
3. **Local Storage:** Information is stored locally in a JSON file.
4. **No Cloud Synchronization:** Data cannot automatically synchronize across multiple devices.
5. **No Authentication:** Multiple users cannot have separate private accounts.
6. **Basic Quiz Functionality:** The initial version does not generate dynamic quizzes.
7. **No Advanced Analytics:** Progress tracking is limited to task completion statistics.
8. **Limited Error Recovery:** If the JSON file becomes corrupted, the application warns the user but does not automatically recover the original data.
9. **No Backup System:** Previous versions of study data are not automatically backed up.

## Future Improvements

- Integrate an LLM API for AI-powered study assistance.
- Add automatic quiz generation.
- Implement document and PDF summarization.
- Add a search function for notes.
- Introduce user authentication.
- Add cloud database integration.
- Develop a graphical interface using Streamlit.

## Learning Outcomes

This project demonstrates practical understanding of Python programming, functions, data structures, JSON serialization, file handling, input validation, and exception handling.