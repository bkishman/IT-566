### Defines the MySQLPersistenceWrapper class

from mysql import connector
from mysql.connector.pooling import MySQLConnectionPool
from infrastructure.expense import Expense


class MySQLPersistenceWrapper:
    # Talks to the MySQL database for the Expense Tracker

    def __init__(self, config):
        self.DATABASE = config["db"]
        self._connection_pool = self._initialize_database_connection_pool()
        self.SELECT_CATEGORY_ID = "SELECT id FROM categories WHERE name = %s"
        self.INSERT_CATEGORY = "INSERT INTO categories (name) VALUES (%s)"
        self.INSERT_EXPENSE = \
            f"INSERT INTO expenses " \
            f"(report_number, report_date, expense_date, category_id, amount, description) " \
            f"values(%s, %s, %s, %s, %s, %s)"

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