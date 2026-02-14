def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """
    #Answer to Task 1
    #if type(lst) != list:                       #Check if input is list type
    #    return "Input is not a list"

    i = 0                                       #This while loop will check for first negative and stop and return
    while i < len(lst):                         #when it is found
        if lst[i] < 0:
            return lst[i]
        i += 1

    return "No negatives"

# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]
#Answer to Task 2
print(find_first_negative([3, 5, -1, 7, -2, 8]))  #Expected output: -1
print(find_first_negative([2, 10, 7, 0]))         #Expected output: No negatives


