# Import database connection function
from dbconfig import dbconfig

# Import getpass to securely input passwords without displaying them
from getpass import getpass

# Import hashlib for hashing the master password
import hashlib

# Import string and random for generating a device secret
import string
import random

# Import sys for exiting the program on error
import sys

# Import rich for styled console output
from rich import print as printc
from rich.console import Console

# Create a rich console object for detailed error output
console = Console()

# Generate a random device secret using uppercase letters and digits
def generateSecret(length = 12):
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k = length))

# Set up the database, tables, and initial configuration
def config():
    db = dbconfig()
    cursor = db.cursor()

    # Notify user that setup is starting
    printc("[green][+] Creating new configuration [/green]")

    # Attempt to create the main database
    try:
        cursor.execute("CREATE DATABASE phantomjs")
    except Exception as e:
        printc("[red][!] An error occurred while trying to create the database")
        console.print_exception(show_locals = True)
        sys.exit(0)

    printc("[green][+] Database 'phantomjs' created")

    # Create table to store master password hash and device secret
    query = "CREATE TABLE phantomjs.secrets (masterhash TEXT NOT NULL, secret TEXT NOT NULL)"
    res = cursor.execute(query)
    printc("[green][+][/green] Table 'secrets' created")

    # Create table to store password entries
    query = "CREATE TABLE phantomjs.entries (name TEXT NOT NULL, url TEXT NOT NULL, email TEXT, username TEXT, pass TEXT NOT NULL)"
    res = cursor.execute(query)
    printc("[green][+][/green] Table 'entries' created")

    # Prompt user to create and confirm a master password
    mp = ""
    while 1:
        mp = getpass("Please enter a master password: ")
        if mp == getpass("Please re-enter the master password: ") and mp != "":
            break
        printc("yellow[-] Please try again.[./yellow]")

    # Hash the master password using SHA-256
    mphash = hashlib.sha256(mp.encode()).hexdigest()
    printc("[green][+][/green] Master Password Hash has been computed")

    # Generate a random device secret
    ds = generateSecret()
    printc("[green][+][/green] Device Secret has been computed")

    # Store the master hash and device secret in the database
    query = "INSERT INTO phantomjs.secrets (masterhash, secret) values (%s, %s)"
    val = (mphash, ds)
    cursor.execute(query, val)
    db.commit()

    # Confirm successful setup
    printc("[green][+][/green] Successfully updated the database")
    printc("[green][+] Configuration complete[/green]")

    # Close the database connection
    db.close()

# Run the configuration setup when the script is executed
config()