import sys
import pathlib
from rich.table import Table
from rich.console import Console
import questionary
# Ensure project root is on sys.path so we can import the `src` package
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from src.commands import TaskManager, NoteTaker, CommandLineInterface
from src.utils import UserInitializer
from src.dbsetup import SqliteSetup

import colorama



console  = Console(width = 40)
colorama.init(autoreset=True)

def main():
    try:
        # Ensure database is set up
        db_setup = SqliteSetup(db_path="data/user_database.db")
        db_setup.setup_all()

        console.print("🔹 Welcome to the Productivity Assistant 🔹", style="bold cyan")
        if len(sys.argv) > 1:
            # Command-line mode for user creation
            CommandLineInterface().run()
        else:
            # Interactive mode
            UserInitializer().initialization()
    except KeyboardInterrupt:
        console.print("\n👋 Goodbye!", style="bold green")
    except Exception as e:
        console.print(f"An error occurred: {e}", style="bold red")

if __name__ == "__main__":
    main()