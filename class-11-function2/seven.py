def outer():
    print('Outer function started')

    def inner():
        print("Inner Function started")


inner()  #NameError 
#how to invoke inner function from outside?