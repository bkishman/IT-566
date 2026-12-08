### Defines the AppServices class

from persistence.mysql_persistence_wrapper import MySQLPersistenceWrapper
from infrastructure.expense import Expense
from typing import List


class AppServices:
    """Sits between the user interface and the persistence layer."""

    def __init__(self, config):
        self.DB = MySQLPersistenceWrapper(config)

    # Returns a list of all Expense objects from the database
    def get_all_expenses(self) -> List[Expense]:
        try:
            return self.DB.select_all_expenses()
        except Exception as e:
            print(f"Problem with get_all_expenses(): {e}")

    # Returns expenses matching the filters; a blank value means no filter
    def filter_expenses(self, start_date="", end_date="", category="") -> List[Expense]:
        matches = []
        for expense in self.get_all_expenses() or []:
            if start_date and expense.expense_date < start_date:
                continue
            if end_date and expense.expense_date > end_date:
                continue
            if category and expense.category != category:
                continue
            matches.append(expense)
        return matches

    # saves one Expense to the database and creates its category if it is new
    def create_expense(self, expense: Expense) -> Expense:
        try:
            category_id = self.DB.get_category_id(expense.category)
            if category_id is None:
                category_id = self.DB.create_category(expense.category)
            expense.category_id = category_id
            return self.DB.create_expense(expense)
        except Exception as e:
            print(f"Problem with create_expense(): {e}")