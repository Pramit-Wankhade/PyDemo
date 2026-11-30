# def deco_example(func):
#     def wrapper():
#         print("Before the function call.")
#         func()
#         print("After the function call.")
        
#     return wrapper

# @deco_example
# def greet():
#     print("Hello, World!")
# greet()


def changecase(func):
    def myinner():
        return func().upper()
    return myinner

@changecase
def myfunction():
    return "Hello, World!"


@changecase
def otherfunction():
    return "Bye Bye!"

print(myfunction())
print(otherfunction())
