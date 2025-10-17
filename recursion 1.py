y = [1,2,3,4,5]
x = list(filter(lambda u : u%2==0,y))
o = list(map(lambda p : p*2,x))
print(o)
