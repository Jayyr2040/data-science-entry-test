def find_and_replace(lst, find_val, replace_val):
    """
    Task 1
    - Create a function that searches for all occurrences of a value (find_val) in a given list (lst) and replaces them with another value (replace_val).
    - lst must be a list.
    - Return the modified list.
    """
    #Answer to Task 1
    #Check if lst is a list type
    if type(lst) == list:
        for item in range(len(lst)):        #Go through each item in the list
            if lst[item] == find_val:       #Find the value to replace
                 lst[item] = replace_val    #Replace with the provided value
    #print(lst)                             #Check for correct modification
    return lst

# Task 2
# Invoke the function "find_and_replace" using the following scenarios:
# - [1, 2, 3, 4, 2, 2], 2, 5
# - ["apple", "banana", "apple"], "apple", "orange"
#Answer to Task 2
find_and_replace([1, 2, 3, 4, 2, 2], 2, 5)                          #Expected Output:
find_and_replace(["apple", "banana", "apple"], "apple", "orange")   #Expected Output:
#find_and_replace({"apple", "banana", "apple"}, "apple", "orange") #Check