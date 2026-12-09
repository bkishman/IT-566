###Creates, filters, exports expense reports###

import json
import csv
import glob
import os
from user_interface import user_interface
from infrastructure.expense import Expense

#Creates expense reports as a class
class ExpenseReport:
    def __init__(self, number, date):
        self.number = number
        self.date = date
        self.expenses = []

#Add expense function for new expense reports
    def add_expense (self, date, expense_category, amount, description):
        self.expenses.append({
            "date": date,
            "expense_category": expense_category,
            "amount": amount,
            "description": description
        })

#Save file as JSON function
    def save_file(self):
        with open(f"expense_report_{self.number}.json", "w") as file:
            json.dump(vars(self), file, indent=4)

#Function for exporting JSON files to CSV
    def export_csv(self):
        with open(f"expense_report_{self.number}.csv", "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["date", "expense_category", "amount", "description"])
            writer.writeheader()
            writer.writerows(self.expenses)

#Function for filtering expense reports
    def filter_expenses(self, start_date="", end_date="", category=""):
        matches = []
        for expense in self.expenses:
            if start_date and expense["date"] < start_date:
                continue
            if end_date and expense["date"] > end_date:
                continue
            if category and expense["expense_category"] != category:
                continue
            matches.append(expense)
        return matches

#Function for loading files into memory for filtering
def load_file(filename):
    with open(filename) as file:
        data = json.load(file)
    report = ExpenseReport(data["number"], data["date"])
    report.expenses = data["expenses"]
    return report

def load_all_reports():
    reports = []
    for filename in glob.glob("expense_report_*.json"):
        reports.append(load_file(filename))
    return reports

# Saves every expense in a report to the database and returns how many were saved
def save_report_to_database(report, service_layer):
    saved = 0
    for item in report.expenses:
        expense = Expense()
        expense.report_number = report.number
        expense.report_date = report.date
        expense.expense_date = item["date"]
        expense.category = item["expense_category"]
        expense.amount = item["amount"]
        expense.description = item["description"]
        if service_layer.create_expense(expense):
            saved += 1
    return saved

def export_expenses_csv(expenses, report_number):
    filename = f"expense_report_{report_number}.csv"
    with open(filename, "w", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["report_number", "report_date", "expense_date",
                         "category", "amount", "description"])
        for expense in expenses:
            writer.writerow([expense.report_number, expense.report_date,
                             expense.expense_date, expense.category,
                             expense.amount, expense.description])
    return filename

### Primary run function. Calls user_interface menu options, called by main.py
def run(service_layer):
    user_interface.show_message("\nHooyah, Shipmate! Thanks for using the N1 Department Expense Tracker. Here are your options:")
    reports = load_all_reports()

    while True:
        choice = user_interface.show_menu()

        if choice == "1":
            number, date = user_interface.get_report_info()
            report = ExpenseReport(number, date)
            while True:
                report.add_expense(*user_interface.get_expense())
                if not user_interface.ask_add_another():
                    break
            save_choice = user_interface.get_save_choice()
            if save_choice in ("1", "3"):
                report.save_file()
                user_interface.show_message("\nSaved to file.")
            if save_choice in ("2", "3"):
                count = save_report_to_database(report, service_layer)
                user_interface.show_message(f"\nSaved {count} expense(s) to database.")
            reports.append(report)

        elif choice == "2":
            start, end, category = user_interface.get_filter_info()
            matches = service_layer.filter_expenses(start, end, category)
            if len(matches) == 0:
                print("No matching expenses.")
            for expense in matches:
                user_interface.show_expense_record(expense)

        elif choice == "3":
            report_number = user_interface.get_report_number("export")
            all_expenses = service_layer.get_all_expenses()
            report_expenses = [e for e in all_expenses
                               if e.report_number == report_number]
            if len(report_expenses) == 0:
                user_interface.show_message("No expenses found for that report.")
            else:
                filename = export_expenses_csv(report_expenses, report_number)
                user_interface.show_message(f"Exported to {filename}")

        elif choice == "4":
            number = user_interface.get_report_number("open")
            filename = f"expense_report_{number}.json"
            if os.path.exists(filename):
                os.startfile(filename)
            else:
                user_interface.show_message("\nReport not found.")

        elif choice == "5":
            print("\nHave a fine Navy day!")
            break

        else:
            user_interface.show_message("\nInvalid choice. Please choose another option.")