def string_reverse(s):
    """
    Task 1
    - Create a function that reverses a given string (s).
    - s must be a string.
    - Return the reversed string.
    """
    #Answer to Task 1
    if type(s) == str:                                #Check if input is string type
        return s[::-1]                                #Take the entire string and step backwards,hence no start stop
    else:
        return "Input is not a string"                #Reminder to user


# Task 2
# Invoke the function "string_reverse" using the following scenarios:
# - "Hello World"
# - "Python"
#Answer to Task 2
print(string_reverse("Hello World"))                  #Expected Output: "dlroW olleH"
print(string_reverse("Python"))                       #Expected Output: "nohtyP"


