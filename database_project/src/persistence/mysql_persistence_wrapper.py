### Defines the MySQLPersistenceWrapper class

from mysql import connector
from mysql.connector.pooling import MySQLConnectionPool


class MySQLPersistenceWrapper:
    # Talks to the MySQL database for the Expense Tracker

    def __init__(self, config):
        self.DATABASE = config["db"]
        self._connection_pool = self._initialize_database_connection_pool()

        # SQL query constants
        self.INSERT_CATEGORY = "INSERT INTO categories (name) VALUES (%s)"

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