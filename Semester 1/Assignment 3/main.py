# 1272261005

# Python assignment to verify if three given sides can form a right-angled triangle.

def rightangledtri_verify(a, b, c):
    """
    Function to verify if the given sides can form a right-angled triangle.
    
    Parameters:
    a (float): Length of the first side.
    b (float): Length of the second side.
    c (float): Length of the third side.
    
    Returns:
    bool: True if the sides can form a right-angled triangle, False otherwise.
    """
    # Sort the sides to identify the hypotenuse
    sides = sorted([a, b, c])
    
    # Check the Pythagorean theorem
    return sides[0]**2 + sides[1]**2 == sides[2]**2

a = float(input("Enter the length of the first side: "))
b = float(input("Enter the length of the second side: "))
c = float(input("Enter the length of the third side: "))
d = rightangledtri_verify(a, b, c)
if d:
    print("The given sides can form a right-angled triangle.")
else:
    print("The given sides cannot form a right-angled triangle.")