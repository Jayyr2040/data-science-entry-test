def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    #Answer to Task 1
    if key in dct:                          #Check for key, did not add check for dictionary type as code will be invalid if input not dict type
        print("Original value:", dct[key])  #Print original value

    dct[key] = value                        #update dictionary value
    #print(dct)                             #Check
    return dct

# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26
# Answer to Task 2
update_dictionary({}, "name", "Alice")          # Expected Output:
update_dictionary({"age": 25}, "age", 26)       # Expected Output: 25