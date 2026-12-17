#create
l1=[]  #empty list
l2=[10,20,30,40,10,20,30,40,"RG",True]
eids=[101,102,103,104]
#     0    1   2   3
#read
print(eids)
#how to read list elements-using indexing
print(eids[0])  #101
print(eids[1])  #102
print(eids[2])  #103
print(eids[3])  #104
#print(eids[7])  #IndexError:index out of range

#update
eids.append(105)
eids[0]=100
print(eids)
#delete
eids.remove(100)
eids.clear()
print(eids)