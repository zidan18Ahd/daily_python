def name():
    nm = input("Enter the first name: ")
    lm = input("Enter the last name: ")
    
    return "{} {}".format(nm, lm)

def display():
    print(name())

display()



#Functions in Python are objects.
#name → refers to function object.
#name() → executes function and returns value.
#display(name) → passes function itself.
#display(name()) → passes returned value.
#Parameters are variables in function definition.
#Arguments are values passed during function call.
#Number of arguments must match parameters.
#.format() should be outside string:
#Correct: "{} {}".format(a,b)
#return sends value back from function.
#print only displays output.
#Indentation is mandatory in Python.
#Functions can be passed as arguments to other functions.