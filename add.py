# Import getpass to safely take password input without showing it
from getpass import getpass

# Import database connection function
from dbconfig import dbconfig

# Import PBKDF2 for deriving a secure key from the master password
from Crypto.Protocol.KDF import PBKDF2

# Import SHA512 to use as the hashing algorithm for key derivation
from Crypto.Hash import SHA512

# Import function for generating random bytes
from Crypto.Random import get_random_bytes

# Import custom AES module for encryption
import aes

# Derive a master key from the master password and secret value
def computemk(masterpass, secret):
    password = masterpass.encode()
    salt = secret.encode()

    # Generate a 32-byte key using PBKDF2 with many iterations for security
    key = PBKDF2(password, salt, 32, count = 1000000, hmac_hash_module = SHA512)
    return key

# Add a new password entry into the database
def add(masterpass, secret, name, url, email, username):
    # Prompt the user to enter the password securely
    password = getpass("Please enter the password: ")

    # Compute the master encryption key
    mk = computemk(masterpass, secret)

    # Encrypt the entered password before storing it
    encrypt = aes.encrypt(key=mk, source=password, keyType='bytes')

    # Connect to the database
    db = dbconfig()
    cursor = db.cursor()

    # SQL query to insert the new entry into the password manager table
    query = "INSERT INTO phantomjs.entries (name, url, email, username, pass) values (%s, %s, %s, %s, %s)"
    val = (name, url, email, username, encrypt)
    cursor.execute(query, val)
    db.commit()

    # Confirm that the entry was added successfully
    print("[green][+][/green] Entry has been added successfully")