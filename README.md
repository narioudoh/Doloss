# DOLOSS: Productivity Assistant CLI

DOLOSS: A command-line productivity tool built in Python that helps users manage tasks and take notes. It features user authentication, role-based access (Task Manager, Note Taker, or Both), and an interactive interface powered by Rich and Questionary.

<<<<<<< HEAD
![DOLOSS productivity assistant interface](assets/doloss-app.svg)
=======
![DOLOSS app screenshot](assets/screenshot.png)
>>>>>>> 1f8cd29 (features update)

## Features

- **User Management**: Create and manage user accounts with roles (Task Manager, Note Taker, or Both).
- **Task Management**: Create, list, prioritize, mark as completed, and delete tasks.
- **Note Taking**: Create categorized notes (personal, work, others), list, and delete them.
- **Interactive CLI**: User-friendly prompts and menus using Questionary.
- **Rich Output**: Colorful and formatted console output with Rich.
- **SQLite Database**: Persistent storage for user data and information.
- **Command-Line Mode**: Support for user creation via command-line arguments.

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd cli-app
   ```

2. **Set up virtual environment** (optional but recommended):
   ```bash
   python -m venv clia
   clia\Scripts\activate  # On Windows
   # or
   source clia/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Application

Run the main application:
```bash
python app/cli.py
```

This will start the interactive mode where you can create or log in as a user.

### Command-Line User Creation

You can create users via command-line arguments:
```bash
python app/cli.py --username <username> --description <description> --userid <userid>
```

Example:
```bash
python app/cli.py --username john_doe --description "A productive user" --userid 1234567
```

### User Roles

- **Tasks_Manager**: Access to task management features (create, list, complete, delete tasks).
- **Note_Taker**: Access to note-taking features (create, list, delete notes).
- **Both**: Access to both task management and note-taking features with the ability to switch between them.

### Task Management

For users with Task Manager role:
- Create tasks with priority levels (least, less, more).
- List all tasks with their status.
- Mark tasks as completed.
- Delete tasks.

### Note Taking

For users with Note Taker role:
- Create notes categorized as personal, work, or others.
- List all notes.
- Delete notes.

## Project Structure

```
cli-app/
├── app/
│   └── cli.py              # Main entry point
├── src/
│   ├── commands.py         # TaskManager, NoteTaker, and CommandLineInterface classes
│   ├── dbsetup.py          # SQLite database setup and user management
│   └── utils.py            # User initialization and utility functions
├── data/                   # Directory for SQLite database (created automatically)
├── requirements.txt        # Python dependencies
├── README.md               # This file
└── clia/                   # Virtual environment (optional)
```

## Dependencies

- `rich`: For rich text and beautiful formatting in the terminal.
- `colorama`: For cross-platform colored terminal text.
- `termcolor`: Additional terminal coloring utilities.
- `questionary`: For interactive command-line prompts.
- `sqlite3`: Built-in Python module for database operations.

## Database

The application uses SQLite for data persistence. The database file `data/user_database.db` is created automatically on first run. It stores user information including username, description, role, and creation timestamp.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License

Copyright (c) 2025 NarioU-sys

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

Learn more about MIT license
