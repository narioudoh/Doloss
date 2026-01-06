from typing import List, Any
import questionary
import random
from dataclasses import dataclass
from src.dbsetup import  UserSetup, SqliteSetup
from src.commands import TaskManager, NoteTaker


@dataclass
class PURPOSE:
    user: str
    role: List[str]
    description: str
    user_id: Any

role= ["Tasks_Manager", "Note_Taker", "Both"]

class UserInitializer:
    def __init__(self):
        self.roles = ["Tasks_Manager", "Note_Taker", "Both"]

    def generate_userid(self,size=7) -> str:
        """Generate a random 7-digit unique user ID."""
        chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
        return "".join(random.choice(chars) 
                    for _ in range(size))

    def initialization(self):
        """Collect user information and launch the correct interface."""
        username = questionary.text("Enter your username:").ask()

        # Check if user already exists
        db_setup = SqliteSetup(db_path="data/user_database.db")
        existing_user = db_setup.get_user(username)

        if existing_user:
            user_id, username, description, role = existing_user
            print(f"\n👋 Welcome back, {username}!")
            print(f"🆔 User ID: {user_id}")
            print(f"👤 Role: {role}\n")
        else:
            description = questionary.text("Enter a short description:").ask()
            role = questionary.rawselect("Select your role:", choices=self.roles).ask()
            user_id = self.generate_userid()

            # Save user data to DB
            db_setup.user_creation(username, description, user_id, role)

            print(f"\n✅ User '{username}' created successfully!")
            print(f"🆔 User ID: {user_id}")
            print(f"👤 Role: {role}\n")

        # Launch corresponding interface
        if role == "Tasks_Manager":
            TaskManager(user_id, db_setup).show_main_menu()
        elif role == "Note_Taker":
            NoteTaker(user_id, db_setup).create_note()
        elif role == "Both":
            print("🧩 You have access to both roles.")
            while True:
                section = questionary.rawselect(
                    "Select which interface to open:",
                    choices=["Task Manager", "Note Taker", "Exit"]
                ).ask()

                if section == "Task Manager":
                    TaskManager(user_id, db_setup).show_main_menu()
                elif section == "Note Taker":
                    NoteTaker(user_id, db_setup).create_note()
                elif section == "Exit":
                    print("👋 Goodbye!")
                    break


# ──────────────────────────────────────────────────────────────
#  ENTRY POINT
# ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("🔹 Welcome to the Productivity Assistant 🔹")
    UserInitializer().initialization()