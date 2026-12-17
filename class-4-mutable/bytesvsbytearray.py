b=bytes([10,20,30,40])
ba=bytearray([10,20,30,40])

#b[0]=11  #TypeError: 'bytes' object does not support item assignment
ba[0]=11 #bytearray - mutable

print(ba)

for ele in ba:
    print(ele)

'''
bytearray is mutable
bytes is immutable
'''