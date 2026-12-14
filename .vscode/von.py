#  working with python creating functions
def greet(name):
    print("Hello", name)

greet("Ada")
# banner machine
def banner(message):
    print("@" * (len(message) + 6))
    print("@@" , (message) , "@@") 
    print("@" * (len(message) + 6))
banner(" hello martin")
banner(" you need help")
banner(" lets add")

# random machine

def random_machine(x):
    return (((x *x)//100)%10000)
        print()
random_machine(4444)