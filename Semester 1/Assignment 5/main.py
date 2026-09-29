# 1272261005

# Write a Python program to check that a string contains only a certain set of characters (in this case a-z, A-Z and 0-9). 

import re
def check_string(s):
    """Checks if the string contains only a-z, A-Z, and 0-9 characters."""
    pattern = r'^[a-zA-Z0-9]+$'
    if re.match(pattern, s):
        return True
    else:
        return False
a = input("Enter a string: ")
if check_string(a):
    print("The string contains only a-z, A-Z, and 0-9 characters.")
else:
    print("The string contains other characters as well.")