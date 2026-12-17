def outer():
    print('Outer function started')

    def inner():
        print("Inner Function started")


    return "Rahul"



result=outer()
print(result)
print(type(result))
