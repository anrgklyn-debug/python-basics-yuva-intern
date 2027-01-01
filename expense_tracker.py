import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"
FIELDS = ["date", "category", "amount"]

SAMPLES = """2026-12-01,Rent,5000
2026-12-02,Food,180
2026-12-03,Travel,60
2026-12-05,Study,450
2026-12-06,Food,220
2026-12-08,Mobile,299
2026-12-10,Travel,120
2026-12-12,Shopping,1200
2026-12-14,Food,150
2026-12-16,Entertainment,350
2026-12-18,Study,200
2026-12-20,Food,260
2026-12-22,Travel,500
2026-12-25,Shopping,800
2026-12-28,Food,190"""


def load_expenses():
    """Read saved expenses from the CSV file."""
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, newline="") as f:
        return [{**row, "amount": float(row["amount"])}
                for row in csv.DictReader(f)]


def save_expenses(expenses):
    """Write all expenses to the CSV file."""
    with open(FILE_NAME, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)


def add_expense(expenses):
    try:
        date = input("Date (YYYY-MM-DD): ").strip()
        date = datetime.strptime(date, "%Y-%m-%d").strftime("%Y-%m-%d")
        category = input("Category: ").strip().title()
        amount = float(input("Amount (Rs): "))
        if not category or not 0 < amount < float("inf"):
            raise ValueError
    except ValueError:
        print("Invalid input. Expense not added.")
        return
    expenses.append({"date": date, "category": category, "amount": amount})
    save_expenses(expenses)
    print("Expense added and saved.")


def add_samples(expenses):
    added = 0
    for line in SAMPLES.splitlines():
        date, category, amount = line.split(",")
        row = {"date": date, "category": category, "amount": float(amount)}
        if row not in expenses:
            expenses.append(row)
            added += 1
    save_expenses(expenses)
    print(added, "sample expenses added.")


def view_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    print(f"{'Date':<12}{'Category':<15}{'Amount (Rs)':>11}")
    print("-" * 38)
    for e in sorted(expenses, key=lambda e: e["date"]):
        print(f"{e['date']:<12}{e['category']:<15}{e['amount']:>11.2f}")


def category_totals(expenses):
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    return totals


def show_totals(expenses):
    totals = category_totals(expenses)
    if not totals:
        print("No expenses yet.")
        return
    for name, total in sorted(totals.items(), key=lambda x: -x[1]):
        print(f"{name:<15} Rs {total:>9.2f}")


def monthly_summary(expenses):
    month = input("Month (YYYY-MM): ").strip()
    try:
        start = datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month.")
        return
    month = start.strftime("%Y-%m")
    rows = [e for e in expenses if e["date"].startswith(month)]
    if not rows:
        print("No expenses in this month.")
        return
    next_month = start.replace(year=start.year + start.month // 12,
                               month=start.month % 12 + 1)
    days = (next_month - start).days
    total = sum(e["amount"] for e in rows)
    totals = category_totals(rows)
    top = max(totals, key=totals.get)
    print(f"\n--- Summary for {start:%B %Y} ---")
    print(f"Number of expenses : {len(rows)}")
    print(f"Total spent        : Rs {total:.2f}")
    print(f"Highest category   : {top} (Rs {totals[top]:.2f})")
    print(f"Average per day    : Rs {total / days:.2f} ({days} days)")


def main():
    expenses = load_expenses()
    print(f"Loaded {len(expenses)} saved expenses.")
    actions = {"1": add_expense, "2": view_expenses, "3": show_totals,
               "4": monthly_summary, "5": add_samples}
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add expense       2. View all")
        print("3. Category totals   4. Monthly summary")
        print("5. Add sample data   6. Exit")
        choice = input("Choose (1-6): ").strip()
        if choice == "6":
            print("Goodbye!")
            break
        if choice in actions:
            actions[choice](expenses)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
