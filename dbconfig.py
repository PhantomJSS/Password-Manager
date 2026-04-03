# Import MySQL connector to establish database connections
import mysql.connector

# Import rich for styled console output and error display
from rich import print as printc
from rich.console import Console

# Create a console instance for printing exceptions
console = Console()

# Function to configure and return a database connection
def dbconfig():
    try:
        # Attempt to connect to the MySQL database using credentials (Credentials have been removed for security purposes)
        db = mysql.connector.connect(
            host = 'localhost',
            user = '',
            passwd = ''
        )

    # Handle connection errors and display detailed traceback
    except Exception as e:
        console.print_exception(show_locals = True)
    
    # Return the database connection object
    return db