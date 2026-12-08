###Entry point for Database Project###

from expense_tracker import expense_tracker
from persistence import mysql_persistence_wrapper
from infrastructure.expense import Expense
from service_layer.app_services import AppServices
import yaml
from argparse import ArgumentParser

def main():    
    args = configure_and_parse_command_line_arguments()
    if args.configfile:
        config = None
        with open(args.configfile, 'r') as f:
            config = yaml.load(f.read(), Loader=yaml.SafeLoader)
        db = mysql_persistence_wrapper.MySQLPersistenceWrapper(config)
        print(f"Database is connected: {db.is_connected()}")
        print(f"Amount column position: {db.ExpenseColumns['amount'].value}")
        print(f"Travel id: {db.get_category_id('Travel')}")
        print(f"Missing id: {db.get_category_id('Nope')}")
        test_expense = Expense()
        test_expense.report_number = "TEST-3"
        test_expense.report_date = "2026-12-07"
        test_expense.expense_date = "2026-12-02"
        test_expense.category_id = db.get_category_id("Travel")
        test_expense.amount = 42.75
        test_expense.description = "Book-style test expense"
        # print(db.create_expense(test_expense))
        for expense in db.select_all_expenses():
            print(expense)
        service_layer = AppServices(config)
        print(f"Service layer expense count: {len(service_layer.get_all_expenses())}")
        print(len(service_layer.filter_expenses("2026-12-02", "", "")))
        print(len(service_layer.filter_expenses("", "2026-12-01", "")))
        print(len(service_layer.filter_expenses("", "", "Nope")))
        new_expense = Expense()
        new_expense.report_number = "TEST-14"
        new_expense.report_date = "2026-12-08"
        new_expense.expense_date = "2026-12-08"
        new_expense.category = "Meals"
        new_expense.amount = 12.34
        new_expense.description = "Service layer test"
        # print(service_layer.create_expense(new_expense))
    expense_tracker.run(service_layer)

#Configure and parse CLI arguments
def configure_and_parse_command_line_arguments():
    parser = ArgumentParser(
        prog="main.py",
        description="Start Expenses Application from Configuration File",
        epilog="POC: Ben Kishman"
    )
    parser.add_argument("-c", "--configfile", help="Configuration File to Load", required=True)

    args = parser.parse_args()
    return args
        
if __name__ == "__main__":
    main()