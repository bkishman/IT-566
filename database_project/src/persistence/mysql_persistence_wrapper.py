### Defines the MySQLPersistenceWrapper class

from mysql import connector
from mysql.connector.pooling import MySQLConnectionPool
from infrastructure.expense import Expense
from typing import List
from enum import Enum


class MySQLPersistenceWrapper:
    # Talks to the MySQL database for the Expense Tracker

    def __init__(self, config):
        self.DATABASE = config["db"]
        self._connection_pool = self._initialize_database_connection_pool()
        self.ExpenseColumns = \
            Enum('ExpenseColumns', [('id', 0), ('report_number', 1),
                ('report_date', 2), ('expense_date', 3), ('category_id', 4),
                ('category', 5), ('amount', 6), ('description', 7)])
        self.SELECT_CATEGORY_ID = "SELECT id FROM categories WHERE name = %s"
        self.INSERT_CATEGORY = "INSERT INTO categories (name) VALUES (%s)"
        self.INSERT_EXPENSE = \
            f"INSERT INTO expenses " \
            f"(report_number, report_date, expense_date, category_id, amount, description) " \
            f"values(%s, %s, %s, %s, %s, %s)"
        self.SELECT_ALL_EXPENSES = \
            f"SELECT expenses.id, report_number, report_date, expense_date, " \
            f"category_id, categories.name, amount, description " \
            f"FROM expenses, categories " \
            f"WHERE (category_id = categories.id)"

    def _initialize_database_connection_pool(self):
        # Creates the connection pool from the YAML settings
        try:
            return MySQLConnectionPool(
                pool_name=self.DATABASE["pool"]["pool_name"],
                pool_size=self.DATABASE["pool"]["pool_size"],
                pool_reset_session=self.DATABASE["pool"]["pool_reset_session"],
                use_pure=True,
                **self.DATABASE["connection"]
            )
        except connector.Error as err:
            print(f"Problem creating connection pool: {err}")

        # Returns True if the connection pool was created
    def is_connected(self):
        return self._connection_pool is not None

        # Adds a new category and returns its ID
    def create_category(self, name):
        try:
            connection = self._connection_pool.get_connection()
            with connection:
                cursor = connection.cursor()
                with cursor:
                    cursor.execute(self.INSERT_CATEGORY, [name])
                    connection.commit()
                    return cursor.lastrowid
        except Exception as e:
            print(f"Problem with create_category(): {e}")

        # Returns the ID of a category by name, or None if it doesn't exist
    def get_category_id(self, name):
        try:
            connection = self._connection_pool.get_connection()
            with connection:
                cursor = connection.cursor()
                with cursor:
                    cursor.execute(self.SELECT_CATEGORY_ID, [name])
                    row = cursor.fetchone()
                    return row[0] if row else None
        except Exception as e:
            print(f"Problem with get_category_id(): {e}")

        # Adds a new expense, sets its ID, and returns the Expense object
    def create_expense(self, expense: Expense) -> Expense:
        """Create a new record in the expenses table."""
        try:
            connection = self._connection_pool.get_connection()
            with connection:
                cursor = connection.cursor()
                with cursor:
                    cursor.execute(self.INSERT_EXPENSE,
                        ([expense.report_number, expense.report_date, expense.expense_date,
                          expense.category_id, expense.amount, expense.description]))
                    connection.commit()
                    expense.id = cursor.lastrowid
                    return expense
        except Exception as e:
            print(f"Problem with create_expense(): {e}")

    # Returns a list of all Expense objects in the database
    def select_all_expenses(self) -> List[Expense]:
        """Returns a list of Expense objects."""
        cursor = None
        results = None
        try:
            connection = self._connection_pool.get_connection()
            with connection:
                cursor = connection.cursor()
                with cursor:
                    cursor.execute(self.SELECT_ALL_EXPENSES)
                    results = cursor.fetchall()
                    expense_list = self._populate_expense_objects(results)
                    return expense_list
        except Exception as e:
            print(f"Problem with select_all_expenses(): {e}")

        # Turns query result rows into a list of Expense objects
    def _populate_expense_objects(self, results: List) -> List[Expense]:
        """Populates and returns a list of Expense objects."""
        expense_list = []
        try:
            for row in results:
                expense = Expense()
                expense.id = row[self.ExpenseColumns['id'].value]
                expense.report_number = row[self.ExpenseColumns['report_number'].value]
                expense.report_date = row[self.ExpenseColumns['report_date'].value]
                expense.expense_date = row[self.ExpenseColumns['expense_date'].value]
                expense.category_id = row[self.ExpenseColumns['category_id'].value]
                expense.category = row[self.ExpenseColumns['category'].value]
                expense.amount = row[self.ExpenseColumns['amount'].value]
                expense.description = row[self.ExpenseColumns['description'].value]
                expense_list.append(expense)
            return expense_list
        except Exception as e:
            print(f"Problem with _populate_expense_objects(): {e}")