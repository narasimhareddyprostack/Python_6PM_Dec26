def outer():
    print("outer function started")

    def inner():
        print("Inner function")
    inner()
    inner()

outer()