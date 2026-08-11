
def decorator(fun): # 1. fun accepts the original function to be decorator
    def wrapper(): #2. decorator logic shud be written in wrapper function
        print("take a gift paper")
        fun() #gift() original function call
        print("add a label to the gift")
    return wrapper # 3. closure


def gift(): #Original function to be decorated without direct modifiction.
    print("smiling buddha is selected as a gift")
gift=decorator(gift) #4. Function aliasing
gift() #wrapper function calling 5.Call using the newname 
 
