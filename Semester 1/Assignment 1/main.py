# 1272261005

# Python assignment to demonstrate CRUD operations on mutable and immutable data structures (list, tuple, dictionary).

# ==============================================================================
# 1. LIST OPERATIONS (MUTABLE)
# ==============================================================================

# Initial list of students
students_list = ["Alice", "Bob", "Charlie"]

def add_student_list(lst, name):
    """1. ADD: Appends a new student to the list."""
    lst.append(name)
    print(f"Added '{name}'. Updated List: {lst}")

def update_student_list(lst, old_name, new_name):
    """2. UPDATE: Replaces an existing student's name."""
    if old_name in lst:
        index = lst.index(old_name)
        lst[index] = new_name
        print(f"Updated '{old_name}' to '{new_name}'. Updated List: {lst}")
    else:
        print(f"'{old_name}' not found in list.")

def delete_student_list(lst, name):
    """3. DELETE: Removes a student from the list."""
    if name in lst:
        lst.remove(name)
        print(f"Deleted '{name}'. Updated List: {lst}")
    else:
        print(f"'{name}' not found in list.")

def display_students_list(lst):
    """4. UTILITY (READ): Displays all students in order."""
    print("Current Students in List:")
    for idx, student in enumerate(lst, start=1):
        print(f"  {idx}. {student}")

def sort_students_list(lst):
    """5. UTILITY (SORT): Sorts the list alphabetically in-place."""
    lst.sort()
    print(f"Sorted List: {lst}")


# ==============================================================================
# 2. TUPLE OPERATIONS (IMMUTABLE)
# ==============================================================================
# Note: Since tuples are immutable, modification functions accept a tuple 
# and return a NEW modified tuple.

students_tuple = ("Alice", "Bob", "Charlie")

def add_student_tuple(tup, name):
    """1. ADD: Concatenates a new element to create an updated tuple."""
    new_tup = tup + (name,)
    print(f"Added '{name}'. Updated Tuple: {new_tup}")
    return new_tup

def update_student_tuple(tup, old_name, new_name):
    """2. UPDATE: Replaces an element by converting to list temporarily."""
    if old_name in tup:
        temp_list = list(tup)
        idx = temp_list.index(old_name)
        temp_list[idx] = new_name
        new_tup = tuple(temp_list)
        print(f"Updated '{old_name}' to '{new_name}'. Updated Tuple: {new_tup}")
        return new_tup
    else:
        print(f"'{old_name}' not found in tuple.")
        return tup

def delete_student_tuple(tup, name):
    """3. DELETE: Removes an element by converting to list temporarily."""
    if name in tup:
        temp_list = list(tup)
        temp_list.remove(name)
        new_tup = tuple(temp_list)
        print(f"Deleted '{name}'. Updated Tuple: {new_tup}")
        return new_tup
    else:
        print(f"'{name}' not found in tuple.")
        return tup

def search_student_tuple(tup, name):
    """4. UTILITY (SEARCH): Returns index location of a student in tuple."""
    if name in tup:
        idx = tup.index(name)
        print(f"'{name}' found at index {idx} in Tuple.")
        return idx
    else:
        print(f"'{name}' not found in tuple.")
        return -1

def count_student_tuple(tup, name):
    """5. UTILITY (COUNT): Counts occurrences of a student in tuple."""
    occurrences = tup.count(name)
    print(f"'{name}' appears {occurrences} time(s) in Tuple.")
    return occurrences


# ==============================================================================
# 3. DICTIONARY OPERATIONS (MUTABLE)
# ==============================================================================
# Keys = Roll Numbers (int), Values = Student Names (str)

students_dict = {
    101: "Alice",
    102: "Bob",
    103: "Charlie"
}

def add_student_dict(dct, roll_no, name):
    """1. ADD: Adds a new key-value pair to the dictionary."""
    if roll_no not in dct:
        dct[roll_no] = name
        print(f"Added Roll No {roll_no}: '{name}'. Updated Dict: {dct}")
    else:
        print(f"Roll No {roll_no} already exists.")

def update_student_dict(dct, roll_no, new_name):
    """2. UPDATE: Modifies value associated with an existing key."""
    if roll_no in dct:
        old_name = dct[roll_no]
        dct[roll_no] = new_name
        print(f"Updated Roll No {roll_no} from '{old_name}' to '{new_name}'. Updated Dict: {dct}")
    else:
        print(f"Roll No {roll_no} not found.")

def delete_student_dict(dct, roll_no):
    """3. DELETE: Removes a key-value pair using pop()."""
    if roll_no in dct:
        removed_name = dct.pop(roll_no)
        print(f"Deleted Roll No {roll_no} ('{removed_name}'). Updated Dict: {dct}")
    else:
        print(f"Roll No {roll_no} not found.")

def search_student_dict(dct, roll_no):
    """4. UTILITY (GET): Retrieves student name by roll number using get()."""
    student = dct.get(roll_no, "Not Found")
    print(f"Search Result for Roll No {roll_no}: {student}")
    return student

def display_all_records_dict(dct):
    """5. UTILITY (ITEMS): Iterates through items() to print structured output."""
    print("Current Dictionary Records:")
    for roll_no, name in dct.items():
        print(f"  Roll No: {roll_no} -> Name: {name}")


# ==============================================================================
# MAIN EXECUTION / TESTING ALL FUNCTIONS
# ==============================================================================

if __name__ == "__main__":
    print("=================== 1. TESTING LIST FUNCTIONS ===================")
    print("Initial List:", students_list)
    add_student_list(students_list, "David")
    update_student_list(students_list, "Bob", "Bobby")
    delete_student_list(students_list, "Charlie")
    display_students_list(students_list)
    sort_students_list(students_list)

    print("\n=================== 2. TESTING TUPLE FUNCTIONS ===================")
    print("Initial Tuple:", students_tuple)
    students_tuple = add_student_tuple(students_tuple, "David")
    students_tuple = update_student_tuple(students_tuple, "Bob", "Bobby")
    students_tuple = delete_student_tuple(students_tuple, "Charlie")
    search_student_tuple(students_tuple, "Bobby")
    count_student_tuple(students_tuple, "Alice")

    print("\n=================== 3. TESTING DICTIONARY FUNCTIONS ===================")
    print("Initial Dictionary:", students_dict)
    add_student_dict(students_dict, 104, "David")
    update_student_dict(students_dict, 102, "Bobby")
    delete_student_dict(students_dict, 103)
    search_student_dict(students_dict, 101)
    display_all_records_dict(students_dict)