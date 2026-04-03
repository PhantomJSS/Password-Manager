# Import argparse for handling command-line arguments
import argparse

# Import getpass to securely input passwords
import getpass

# Import hashlib for hashing the master password
import hashlib

# Import database connection function
from dbconfig import dbconfig

# Import modules for adding, retrieving, and generating passwords
import add
import retrieve
import password

# Import pyperclip for copying passwords to clipboard
import pyperclip

# Import rich for styled console output
from rich import print as printc
from rich.console import Console
from rich.table import Table

# Create argument parser
arg = argparse.ArgumentParser(description='Description')

# Define command-line arguments
arg.add_argument('option', help='Add an Entry, View an Entry, Generate a Password')
arg.add_argument('-n', '--name', help='Please enter the site name')
arg.add_argument('-u', '--url', help='Please enter the site url')
arg.add_argument('-e', '--email', help='Please enter the email')
arg.add_argument('-l', '--username', help='Please enter the username')
arg.add_argument('-s', '--length', help='Please specify the length of password you wish to generate', type='int')
arg.add_argument('-c', '--copy', action='store_true', help='Copy the desired password to the clipboard')

# Parse arguments from command line
args = arg.parse_args()

# Validate the master password against stored hash in database
def validate():
    masterpass = getpass("Please enter the master password: ")
    hashed = hashlib.sha256(masterpass.encode()).hexdigest()

    # Retrieve stored hash and secret from database
    db = dbconfig()
    cursor = db.cursor()
    query = 'SELECT * FROM phantomjs.secrets'
    cursor.execute(query)
    result = cursor.fetchall()[0]

    # Compare input hash with stored hash
    if hashed != result[0]:
        printc("[red][!] Incorrect master password inputted, please try again [/red]")
        return None
    
    # Return master password and secret if valid
    return [masterpass, result[1]]

# Main program logic based on selected option
def main():

    # Handle adding a new entry
    if args.option in ['add', 'a']:

        # Ensure required fields are provided
        if args.name == None or args.url == None or args.username == None:
            if args.name == None:
                printc('[red][!][/red] Please include the site name')
            if args.url == None:
                printc('[red][!][/red] Please include the site url')
            if args.username == None:
                printc('[red][!][/red] Please include the username')
            return
        
        # Default email to empty string if not provided
        if args.email == None:
            args.email = ''

        # Validate user before adding entry
        result = validate()
        if result is not None:
            add.add(result[0], result[1], args.name, args.url, args.email, args.username)

    # Handle viewing stored entries
    if args.option in ['view', 'v']:
        result = validate()

        # Build search filters from provided arguments
        search = {}
        
        if args.name is not None:
            search['name'] = args.name
        if args.url is not None:
            search['url'] = args.url
        if args.email is not None:
            search['email'] = args.email
        if args.username is not None:
            search['username'] = args.username
        
        # Retrieve matching entries if validation succeeds
        if result is not None:
            retrieve.retrieve(result[0], result[1], search, decrypt=args.copy)
    
    # Handle password generation
    if args.option in ['generate', 'g']:

        # Ensure length is provided
        if args.length == None:
            printc("[red][!][/red] Please input the length of password you wish to generate")
            return

        # Generate password and copy to clipboard
        copied = password.generatePass(args.length)
        pyperclip.copy(copied)

        # Confirm successful copy
        printc("[green][+][/green] Password has been successfully copied to the clipboard")

# Run the main function
main()