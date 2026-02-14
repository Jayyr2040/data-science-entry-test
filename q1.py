def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    #Answer to Task 1
    #If both x and y are numeric (int or float)
    if type(x) in (int, float) and type(y) in (int, float):
        x, y = y, x                         # Swap x and y values
        print("x = ", x, ",", "y = ", y)    # Print the swap values of x and y
        return x, y
    else:                                   #If both x and y are not numeric
        return -1

# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17
# Answer to Task 2
swap("Apple",10)                        #Expected Output:
swap(9,17)                              #Expected Output: x = 17, y = 9

