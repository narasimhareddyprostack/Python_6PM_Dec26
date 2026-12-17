#Membership Operators  - To verify element present in seq or not
eids=[101,102,103,104] 
cids=(101,102,103,104)
order_ids={1,1,1,1,2,3,4,2,3,4}
ename="Rahul"  #sequence of char
numbers=range(100) #generate sequence of integers

print(101 in eids)     #True
print(109 not in eids) #True
print(109 in eids)     #False
print('c' in ename)    #False

print(51 in numbers)   #True