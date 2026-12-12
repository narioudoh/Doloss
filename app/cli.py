import os
import sys
import pathlib
from rich.table import Table
from rich.console import Console
import questionary
# Ensure project root is on sys.path so we can import the `src` package
project_root = str(pathlib.Path(__file__).resolve().parents[1])
sys.path.insert(0, project_root)
from src.commands import TaskManager, NoteTaker, CommandLineInterface
from src.utils import UserInitializer
from src.dbsetup import SqliteSetup

import colorama
try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(project_root, ".env"))
except ImportError:
    pass


console  = Console(width = 40)
colorama.init(autoreset=True)


def main():
    try:
        db_path = os.getenv("DOLOSS_DB")
        if db_path:
            db_path = str(pathlib.Path(project_root) / db_path)
        else:
            db_path = os.path.join(project_root, "data", "user_database.db")
        # Ensure database is set up
        db_setup = SqliteSetup(db_path=db_path)
        db_setup.setup_all()

        console.print("🔹 Welcome to the Productivity Assistant 🔹", style="bold cyan")
        if len(sys.argv) > 1:
            # Command-line mode for user creation
            CommandLineInterface().run(db_path=db_path)
        else:
            # Interactive mode
            UserInitializer().initialization()
    except KeyboardInterrupt:
        console.print("\n👋 Goodbye!", style="bold green")
    except Exception as e:
        console.print(f"An error occurred: {e}", style="bold red")


if __name__ == "__main__":
    main()