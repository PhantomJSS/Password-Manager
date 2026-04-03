# Import random for selecting random characters
import random

# Import string to access character sets (letters, digits, punctuation)
import string

# Generate a random password of specified length
def generatePass(length):
    # Build password by randomly choosing characters from a combined set
    return ''.join([random.choice(string.ascii_letters + string.digits + string.punctuation) for n in range(length)])