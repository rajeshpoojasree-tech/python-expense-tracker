from datetime import date
from pathlib import Path
import json

# Save files in the same folder as your Python program
folder = Path(__file__).resolve().parent
data_file = folder / "Expenses.json"
log_file = folder / "Expenses.txt"

# Load previous records
if data_file.exists():
    with open(data_file, "r", encoding="utf-8") as file:
        data = json.load(file)
else:
    data = {}

today = date.today()
month = today.strftime("%Y-%m")

print("Welcome to Expense Tracker!")
print("--------------------------------")

# Ask for pocket money only once per month
if month not in data:
    pocket_money = int(input("Enter your monthly pocket money: "))

    data[month] = {
        "pocket_money": pocket_money,
        "expenses": []
    }

    with open(data_file, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

# Get this month's records
current_month = data[month]
pocket_money = current_month["pocket_money"]

# Calculate previous spending
previous_total = sum(
    entry["total"] for entry in current_month["expenses"]
)

balance = pocket_money - previous_total

print("Monthly Pocket Money:", pocket_money, "Rupees")
print("Total Spent So Far:", previous_total, "Rupees")
print("Available Balance:", balance, "Rupees")
print("--------------------------------")

add_expense = input("Do you want to enter expenses? ").strip().lower()

if add_expense == "yes":

    categories = [
        "Electricity",
        "Food",
        "Travel",
        "Groceries",
        "Toiletries",
        "Stationery",
        "Fun",
        "Medical",
        "Miscellaneous"
    ]

    expenses = {}

    for category in categories:
        while True:
            amount = input(
                f">>> Enter your {category.lower()} expense (or none): "
            ).strip().lower()

            if amount == "none":
                expenses[category] = 0
                break

            if amount.isdigit():
                expenses[category] = int(amount)
                break

            print("Please enter a whole number or 'none'.")

    # Calculate today's expenses
    total = sum(expenses.values())

    # Save this entry
    entry = {
        "date": str(today),
        "categories": expenses,
        "total": total
    }

    current_month["expenses"].append(entry)

    # Save updated records
    with open(data_file, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    # Calculate remaining balance
    remaining = balance - total
    monthly_total = previous_total + total

    # Write daily log to Notepad file
    with open(log_file, "a", encoding="utf-8") as file:
        file.write("\n====================================\n")
        file.write(f"Date                  : {today}\n")
        file.write("====================================\n")

        for category, amount in expenses.items():
            file.write(f"{category:<22}: {amount}\n")

        file.write("------------------------------------\n")
        file.write(f"Total for today       : {total}\n")
        file.write(f"Monthly expenses      : {monthly_total}\n")
        file.write(f"Remaining balance     : {remaining}\n")
        file.write("====================================\n")

    # Display summary
    print()
    print("========== EXPENSE SUMMARY ==========")
    print("Date:", today)
    print("Monthly Pocket Money:", pocket_money, "Rupees")
    print("Previous Balance:", balance, "Rupees")
    print("Today's Expenses:", total, "Rupees")
    print("Total Monthly Expenses:", monthly_total, "Rupees")
    print("Remaining Pocket Money:", remaining, "Rupees")
    print("=====================================")

else:
    print("Alright! :)")
