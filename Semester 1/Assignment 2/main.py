# 1272261005

# Python assignment to find the maximum of three numbers using different methods.

# Method 1
def if_else_max_example(x,y,z):
    """Returns the maximum of three numbers using if-else statements."""
    if x >= y and x >= z:
        return x
    elif y >= x and y >= z:
        return y
    else:
        return z

# Method 2
def sorted_max_example(x,y,z):
    """Returns the maximum of three numbers using sorted()."""
    return sorted([x, y, z])[-1]

# Method 3
def max_function_example(x,y,z):
    """Returns the maximum of three numbers using max()."""
    return max(x, y, z)

if __name__ == "__main__":
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    c = int(input("Enter third number: "))
    if_else_max = if_else_max_example(a, b, c)
    print(f"Maximum using if-else: {if_else_max}")