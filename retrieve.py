# Import database connection function
from dbconfig import dbconfig

# Import function to compute the master encryption key
from add import computemk

# Import AES module for password decryption
import aes

# Import pyperclip to copy decrypted passwords to clipboard
import pyperclip

# Import rich for styled console output and tables
from rich import print as printc
from rich.console import Console
from rich.table import Table

# Retrieve matching password entries from the database
def retrieve(masterpass, secret, search, decrypt = False):
    db = dbconfig()
    cursor = db.cursor()

    # Build query based on whether search filters were provided
    query = ""
    if len(search) == 0:
        query = "SELECT * FROM phantomjs.entries"
    else:
        query = "SELECT * FROM phantomjs.entries WHERE "
        for i in search:
            query += f"{i} = '{search[i]}' AND "
        query = query[:-5]
    
    # Execute the query and fetch all matching results
    cursor.execute(query)
    results = cursor.fetchall()

    # Notify user if no matching entries were found
    if len(results) == 0:
        printc("[yellow][-][/yellow] No results have been found for the search")
        return
    
    # Show results in a table when not decrypting or when multiple matches exist
    if (decrypt and len(results)>1) or (not decrypt):
        table = Table(title="Results")
        table.add_column("Site Name")
        table.add_column("Site URL")
        table.add_column("Email")
        table.add_column("Username")
        table.add_column("Password")

        # Hide stored passwords when displaying search results
        for i in results:
            table.add_row(i[0], i[1], i[2], i[3], "{hiddent}")

        console = Console()
        console.print(table)

        return
    
    # Decrypt and copy the password only if exactly one result is found
    if len(results) == 1 and decrypt:
        mk = computemk(masterpass, secret)
        decrypt = aes.decrypt(key=mk, source=results[0][4], keyType='bytes')

        # Copy decrypted password to clipboard
        pyperclip.copy(decrypt.decode())
        printc("[green][+][/green] Password has been copied to the clipboard")

    # Close the database connection
    db.close()