eid=101
print(type(eid))

esal=45000.45
print(type(esal))

ename="Rahul"
print(type(ename))

avail=False 
print(type(avail))

c=10+20j
print(type(c))


eids=[101,102,103,104]          #list
enames=("RG","SG","PG","Modi")   #tupe
order_ids={10001,1001,1001,1002}#set
emp={"eid":101,"ename":"Rahul"} #dict

print(type(eids))
print(type(enames))
print(type(order_ids))
print(type(emp))


b=bytes([10,20,30,40,255])
ba=bytearray([10,20,30,255])
fz=frozenset({10,10,10,10,10})
numbers=range(100)
n=None 

print(type(b))
print(type(ba))
print(type(fz))
print(type(numbers))
print(type(n))