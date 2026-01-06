import sqlite3
from dataclasses import dataclass
from typing import Optional, Any, Union
import logging
 
logging.basicConfig(level=logging.INFO)
logger= logging.getLogger(__name__)


@dataclass
class UserSetup:
    username: str
    description: str
    user_id: str
    
class SqliteSetup:
    """Setup Sqlite infrastructure for user management"""

    def __init__(self, db_path: str):
        self.db_path = db_path
        self.connection = sqlite3.connect(db_path)
        self.cursor = self.connection.cursor()

    def setup_all(self):
        """Run complete setup"""
        logger.info("Starting SQLite setup...")

        self.create_tables()

        logger.info("SQLite setup completed successfully!")

    def user_creation(self, username: str, description: str, user_id: str, role: str):
        """Create a new user in the database"""
        try:
            self.cursor.execute("""
                INSERT INTO user_info (user_id, username, description, role)
                VALUES (?, ?, ?, ?)
            """, (user_id, username, description, role))
            self.connection.commit()
            logger.info(f"User {username} created successfully.")
        except sqlite3.Error as e:
            logger.error(f"Error creating user: {e}")

    def get_user(self, username: str):
        """Retrieve user data by username"""
        try:
            self.cursor.execute("""
                SELECT user_id, username, description, role FROM user_info WHERE username = ?
            """, (username,))
            return self.cursor.fetchone()
        except sqlite3.Error as e:
            logger.error(f"Error retrieving user: {e}")
            return None

    def create_tables(self):
        """Create all tables with optimized schemas"""

        tables = {
            "user_info": """
                CREATE TABLE IF NOT EXISTS user_info (
                    user_id TEXT NOT NULL,
                    username TEXT NOT NULL,
                    description TEXT NOT NULL,
                    role TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    PRIMARY KEY (user_id)
                )
            """,
            "tasks": """
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id TEXT NOT NULL,
                    task_name TEXT NOT NULL,
                    priority TEXT NOT NULL,
                    completed BOOLEAN DEFAULT FALSE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES user_info (user_id)
                )
            """,
            "notes": """
                CREATE TABLE IF NOT EXISTS notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id TEXT NOT NULL,
                    note TEXT NOT NULL,
                    category TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES user_info (user_id)
                )
            """
        }
        for table_name in tables:
            self.cursor.execute(tables[table_name])
            logger.info(f"Table: {table_name} is created successfully.")
        self.connection.commit()

        # Migrate existing data if role column doesn't exist
        try:
            self.cursor.execute("ALTER TABLE user_info ADD COLUMN role TEXT DEFAULT 'Both'")
            self.connection.commit()
            logger.info("Added role column to existing table.")
        except sqlite3.OperationalError:
            # Column already exists
            pass

    # Task CRUD methods
    def create_task(self, user_id: str, task_name: str, priority: str):
        """Create a new task for a user"""
        try:
            self.cursor.execute("""
                INSERT INTO tasks (user_id, task_name, priority)
                VALUES (?, ?, ?)
            """, (user_id, task_name, priority))
            self.connection.commit()
            logger.info(f"Task '{task_name}' created for user {user_id}.")
        except sqlite3.Error as e:
            logger.error(f"Error creating task: {e}")

    def get_tasks(self, user_id: str):
        """Get all tasks for a user"""
        try:
            self.cursor.execute("""
                SELECT id, task_name, priority, completed FROM tasks WHERE user_id = ?
                ORDER BY created_at
            """, (user_id,))
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            logger.error(f"Error retrieving tasks: {e}")
            return []

    def update_task_status(self, task_id: int, completed: bool):
        """Update task completion status"""
        try:
            self.cursor.execute("""
                UPDATE tasks SET completed = ? WHERE id = ?
            """, (completed, task_id))
            self.connection.commit()
            logger.info(f"Task {task_id} status updated.")
        except sqlite3.Error as e:
            logger.error(f"Error updating task: {e}")

    def delete_task(self, task_id: int):
        """Delete a task"""
        try:
            self.cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            self.connection.commit()
            logger.info(f"Task {task_id} deleted.")
        except sqlite3.Error as e:
            logger.error(f"Error deleting task: {e}")

    # Note CRUD methods
    def create_note(self, user_id: str, note: str, category: str):
        """Create a new note for a user"""
        try:
            self.cursor.execute("""
                INSERT INTO notes (user_id, note, category)
                VALUES (?, ?, ?)
            """, (user_id, note, category))
            self.connection.commit()
            logger.info(f"Note created for user {user_id}.")
        except sqlite3.Error as e:
            logger.error(f"Error creating note: {e}")

    def get_notes(self, user_id: str):
        """Get all notes for a user"""
        try:
            self.cursor.execute("""
                SELECT id, note, category FROM notes WHERE user_id = ?
                ORDER BY created_at
            """, (user_id,))
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            logger.error(f"Error retrieving notes: {e}")
            return []

    def delete_note(self, note_id: int):
        """Delete a note"""
        try:
            self.cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
            self.connection.commit()
            logger.info(f"Note {note_id} deleted.")
        except sqlite3.Error as e:
            logger.error(f"Error deleting note: {e}")
        
if __name__ == "__main__":
    db_setup = SqliteSetup(db_path="data/user_database.db")
    db_setup.setup_all()
    
