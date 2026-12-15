import os
import sys

if __package__ is None or __package__ == "":
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)

from src.game import play_game


def main():
    try:
        while True:
            play_game()
            again = input("\nPlay again? (y/n): ").strip().lower()
            if again != "y":
                print("Thanks for playing.")
                break
            print()
    except (KeyboardInterrupt, EOFError):
        print("\nGame exited.")


if __name__ == "__main__":
    main()
