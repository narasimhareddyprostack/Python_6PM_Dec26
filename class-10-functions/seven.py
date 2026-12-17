def add(a,*b):
    print("a value:",a, "- b value:",b) 



add(10,20)             #
add(10,20,30)          #TypeError
add(10,20,30,40)
add(10,20,30,40,50)
add(10,20,30,40,50,60)


#b is - variable length arg - to get the remaining elementts