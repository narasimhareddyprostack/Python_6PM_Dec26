emp={
    "eid":101,
    "ename":"RG",
    "esal":45000.45
}
#read
print(emp)
#how to read dict values - using keys
print(emp['eid'])    #101
print(emp['ename'])
print(emp['esal'])   #45000.45
print(emp['avail'])  #KeyError
print(emp['email'])  #KeyError