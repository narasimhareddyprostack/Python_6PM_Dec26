def outer():
    #print('Outer function started')

    def inner():
        print("Inner Function started")


    return inner


inner=outer()
inner()
inner()
inner()
inner()

