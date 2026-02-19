mi_tuple = (1,2,3,4)

print(type(mi_tuple))
print(mi_tuple[2])

mi_tuple2 = (1,2,3,4)
mi_tuple2 = list(mi_tuple2)

print(mi_tuple2)
print(type(mi_tuple2))

t = (1,2,3,1)

x, y, z, w = t

print(x, y, z, w)

print(t.count(1))
print(t.index(2))