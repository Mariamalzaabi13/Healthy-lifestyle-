from datetime import datetime
from pathlib import Path
from time import sleep

FILE = Path("reminders.txt")
FORMAT = "%Y-%m-%d %H:%M"

def add_reminder(username):
    kind = input("1. Water  2. Medicine: ").strip()
    if kind == "1":
        message = "Time to drink water!"
    elif kind == "2":
        name = input("Medicine name: ").strip()
        if not name or "|" in name:
            print("Please don't use | in the medicine name.")
            return
        message = "Medicine reminder: " + name
    else:
        print("Invalid input. Choose 1 or 2.")
        return

    due = datetime.strptime(input("Due date and time (YYYY-MM-DD HH:MM): ").strip(), FORMAT)
    if due <= datetime.now():
        print("Please enter a time in the future.")
        return
    with FILE.open("a", encoding="utf-8") as file:
        file.write(f"{username}|{message}|{due.strftime(FORMAT)}|Pending\n")
    print("Saved. Select 3 to start checking your reminders.")



def reminder_menu(username):
    username = username.strip().lower()
    if not username or "|" in username:
        print("Invalid username.")
        return

    while True:
        choice = input("\n1. Add  2. View  3. Start  4. Exit: ").strip()
        try:
            if choice == "4":
                return
            if choice == "1":
                add_reminder(username)
                continue
            if choice not in ("2", "3"):
                print("Invalid input. Please choose 1, 2, 3 or 4.")
                continue

            lines = FILE.read_text(encoding="utf-8").splitlines() if FILE.exists() else []
            rows = [line.split("|") for line in lines if line.strip()]
            if any(len(row) != 4 for row in rows):
                print("Check reminders.txt as some rows might be incorrectly formatted.")
                continue
            mine = [row for row in rows if row[0] == username]
            if choice == "2":
                if not mine:
                    print("No reminders found.")
                for user, message, due, status in mine:
                    print(message, "|", due, "|", status)
            else:
                print("Keep the application running. Press Ctrl+C to stop.")
                for row in sorted(mine, key=lambda item: item[2]):
                    if row[3] == "Pending":
                        due = datetime.strptime(row[2], FORMAT)
                        sleep(max(0, (due - datetime.now()).total_seconds()))
                        print("REMINDER:", row[1])
                        row[3] = "Shown"
                        FILE.write_text("".join("|".join(r) + "\n" for r in rows), encoding="utf-8")
                print("You have no pending reminders.")
        except ValueError:
            print("Incorrect format used for date/time. Use YYYY-MM-DD HH:MM.")
        except OSError:
            print("Unable to read or save reminders.txt.")
        except KeyboardInterrupt:
            print("\nStopped.")


def run_reminder_menu(water_ml, goal_ml):
    print(f"Water recorded: {water_ml}/{goal_ml} ml")
    reminder_menu(input("Username: "))
    return water_ml


if __name__ == "__main__":
    reminder_menu(input("Username: "))
