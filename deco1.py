

def decorate(fun):
    def wrapper():
        print("taking required things for making cake")
        fun()
        print("adding candle on the cake")
    return wrapper

def bake_cake():
    print("Chocalate flavout cake selected")
bake_cake=decorate(bake_cake)
bake_cake()

print("===================================================================")

#giving 1 parameter to original funtion. parameter is cost!
def decorate(fun):
    def wrapper(cost): #1. change
        print("taking required things for making cake")
        fun(cost) #2. change
        print("adding candle on the cake")
    return wrapper

def bake_cake(cost):
    print("Chocalate flavout cake selected and price is ", cost)
bake_cake=decorate(bake_cake)
bake_cake(500)#3 . change

print("===================================================================")

#giving 1 parameter to original funtion. parameter is cost!
def decorate(fun):
    def wrapper(cost, shop): #1. change
        print("taking required things for making cake")
        fun(cost, shop) #2. change
        print("adding candle on the cake")
    return wrapper

def bake_cake(cost, shop):
    print(f"Chocalate flavout cake selected, price is {cost} and shope name is {shop}")
bake_cake=decorate(bake_cake)
bake_cake(500, "Hrashit bakery")#3 . change


print("===================================================================")

def decorate(fun):
    def wrapper(*args, **kwargs): #1. change
        print("taking required things for making cake")
        fun(*args, **kwargs) #2. change
        print("adding candle on the cake")
    return wrapper
@decorate #TO MAKING AUTOMATIC DECORATOR
def bake_cake(*args,**kwargs):
    print("Chocalate flavout cake selected and the ingridiants are", args, kwargs)
#bake_cake=decorate(bake_cake)
bake_cake('egg', 'bread', 'cream', 'sugar', cream='venila', bread='brown bread')#3 . change
