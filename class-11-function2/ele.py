def calculate(a,b):

    def add():
        print(a+b)

    def sub():
        print(a-b)

    def multi():
        print(a*b)

    return add,sub,multi 
    #return 100

result=calculate(100,200)
print(result)
print(result[0])
print(result[1])
print(result[2])
result[0]()   #300
result[1]()   #-100
result[2]()   #-100

    

