import argparse
import questionary
from pathlib import Path
from typing import List, Optional, Tuple
from src.dbsetup import SqliteSetup


class TaskManager:
    def __init__(self, user_id: str, db_setup: SqliteSetup):
        self.user_id = user_id
        self.db_setup = db_setup
        # Load existing tasks from DB
        self.tasks: List[Tuple[int, str, str, bool]] = []  # (id, task_name, priority, completed)
        self.load_tasks()

    def load_tasks(self):
        """Load tasks from database"""
        db_tasks = self.db_setup.get_tasks(self.user_id)
        self.tasks = [(id, name, priority, bool(completed)) for id, name, priority, completed in db_tasks]

    def create_tasks(self, priority: Optional[List[str]] = None) -> List[Tuple[int, str, str, bool]]:
        """Create a new task and add it to the list."""
        if priority is None:
            priority = ["least", "less", "more"]

        task = questionary.text("Enter a task to manage:").ask()
        if not task:
            print("⚠️ No task entered.")
            return self.tasks

        priority_level = questionary.rawselect(
            "Select the priority level for this task:",
            choices=priority
        ).ask()

        # Save to DB
        self.db_setup.create_task(self.user_id, task, priority_level)
        # Reload tasks
        self.load_tasks()
        print(f"✅ Task '{task}' added with priority '{priority_level}'.")
        return self.tasks

    def list_tasks(self, show_completed: bool = True) -> List[Tuple[int, str, str, bool]]:
        """List tasks and their status."""
        if not self.tasks:
            print("\n📭 No tasks available. Add some tasks first.")
            return self.tasks

        print("\n📋 Current Tasks:")
        for idx, (task_id, task, priority, completed) in enumerate(self.tasks, start=1):
            if not show_completed and completed:
                continue
            status = "✅ Completed" if completed else "❌ Pending"
            print(f"{idx}. {task} [Priority: {priority}] - {status}")

        return self.tasks

    def delete_task(self):
        """Delete a selected task."""
        if not self.tasks:
            print("⚠️ No tasks to delete.")
            return

        task_choices = [f"{task} (Priority: {priority})" for _, task, priority, _ in self.tasks]
        task_to_delete = questionary.select(
            "Select a task to delete:",
            choices=task_choices
        ).ask()

        for task_id, task, priority, _ in self.tasks:
            if f"{task} (Priority: {priority})" == task_to_delete:
                confirm = questionary.confirm(f"Are you sure you want to delete '{task}'?").ask()
                if confirm:
                    self.db_setup.delete_task(task_id)
                    self.load_tasks()  # Reload after delete
                    print(f"🗑️ Task '{task}' deleted successfully.")
                else:
                    print("❎ Deletion cancelled.")
                break

        if not self.tasks:
            print("✅ All tasks cleared — your list is now empty!")

    def mark_task_completed(self):
        """Mark a selected task as completed."""
        if not self.tasks:
            print("⚠️ No tasks to mark as completed.")
            return

        pending_tasks = [f"{task} (Priority: {priority})" for _, task, priority, completed in self.tasks if not completed]
        if not pending_tasks:
            print("🎉 All tasks are already completed!")
            return

        task_to_complete = questionary.select(
            "Select a task to mark as completed:",
            choices=pending_tasks
        ).ask()

        for task_id, task, priority, completed in self.tasks:
            if f"{task} (Priority: {priority})" == task_to_complete:
                confirm = questionary.confirm(f"Mark '{task}' as completed?").ask()
                if confirm:
                    self.db_setup.update_task_status(task_id, True)
                    self.load_tasks()  # Reload after update
                    print(f"✅ Task '{task}' marked as completed.")
                else:
                    print("❎ Operation cancelled.")
                break

    def show_main_menu(self):
        """Display the main interactive menu."""
        while True:
            choice = questionary.rawselect(
                "What would you like to do?",
                choices=[
                    "Create a task",
                    "List tasks",
                    "Mark task as completed",
                    "Delete a task",
                    "Exit"
                ]
            ).ask()

            if choice == "Create a task":
                self.create_tasks()
            elif choice == "List tasks":
                self.list_tasks()
            elif choice == "Mark task as completed":
                self.mark_task_completed()
            elif choice == "Delete a task":
                self.delete_task()
            elif choice == "Exit":
                print("👋 Goodbye!")
                break


###################################################################################################
class NoteTaker:
    def __init__(self, user_id: str, db_setup: SqliteSetup):
        self.user_id = user_id
        self.db_setup = db_setup
        # Load existing notes from DB
        self.notes: List[Tuple[int, str, str]] = []  # (id, note, category)
        self.load_notes()

    def load_notes(self):
        """Load notes from database"""
        db_notes = self.db_setup.get_notes(self.user_id)
        self.notes = [(id, note, category) for id, note, category in db_notes]

    def create_note(self, categories: Optional[List[str]] = None) -> List[Tuple[int, str, str]]:
        """Create and save a note."""
        if categories is None:
            categories = ["personal", "work", "others"]

        note = questionary.text("Enter a note:").ask()
        if not note:
            print("⚠️ No note entered.")
            return self.notes

        category = questionary.rawselect(
            "Select the category for this note:",
            choices=categories
        ).ask()

        # Save to DB
        self.db_setup.create_note(self.user_id, note, category)
        # Reload notes
        self.load_notes()
        print(f"✅ Note added under category '{category}'.")
        return self.notes

    def list_notes(self) -> List[Tuple[int, str, str]]:
        """List all notes."""
        if not self.notes:
            print("\n📭 No notes available. Add some notes first.")
            return self.notes

        print("\n🗒️ Current Notes:")
        for idx, (_, note, category) in enumerate(self.notes, start=1):
            print(f"{idx}. {note} [Category: {category}]")

        return self.notes

    def delete_note(self):
        """Delete a selected note."""
        if not self.notes:
            print("⚠️ No notes to delete.")
            return

        note_choices = [f"{note} (Category: {category})" for _, note, category in self.notes]
        note_to_delete = questionary.rawselect(
            "Select a note to delete:",
            choices=note_choices
        ).ask()

        for note_id, note, category in self.notes:
            if f"{note} (Category: {category})" == note_to_delete:
                confirm = questionary.confirm(f"Are you sure you want to delete '{note}'?").ask()
                if confirm:
                    self.db_setup.delete_note(note_id)
                    self.load_notes()  # Reload after delete
                    print(f"🗑️ Note '{note}' deleted successfully.")
                else:
                    print("❎ Deletion cancelled.")
                break

        if not self.notes:
            print("✅ All notes cleared — your list is now empty!")


    def show_main_menu(self):
        """Display the main interactive menu."""
        while True:
            choice = questionary.rawselect(
                "What would you like to do?",
                choices=[
                    "Create a note",
                    "List notes",
                    "Delete a note",
                    "Exit"
                ]
            ).ask()

            if choice == "Create a note":
                self.create_note()
            elif choice == "List notes":
                self.list_notes()
            elif choice == "Delete a note":
                self.delete_note()
            elif choice == "Exit":
                print("👋 Goodbye!")
                break


###################################################################################################
class CommandLineInterface:
    """Handles argument parsing and user creation."""
    def __init__(self):
        self.parser = argparse.ArgumentParser(description="User creation interface.")
        self.setup_arguments()

    def setup_arguments(self):
        self.parser.add_argument('--username', type=str, required=True, help='Username of the user')
        self.parser.add_argument('--description', type=str, required=True, help='Description of the user')
        self.parser.add_argument('--userid', type=int, required=True, help='User ID')
        self.parser.add_argument('--role', choices=['Tasks_Manager', 'Note_Taker', 'Both'], default='Both', help='User role')

    def parse_arguments(self):
        return self.parser.parse_args()

    def run(self, db_path: str = None):
        import os
        import pathlib
        project_root = str(pathlib.Path(__file__).resolve().parents[1])
        if db_path is None:
            db_path = os.path.join(project_root, "data", "user_database.db")
        args = self.parse_arguments()
        db_setup = SqliteSetup(db_path=db_path)
        db_setup.user_creation(args.username, args.description, args.userid, args.role)
        print(f"User Created: {args.username}")
