mi_set = set({1,2,3,4,5})
mi_set2 = {1,2,3,4}
print(type(mi_set))
print(mi_set)

print(type(mi_set2))

s1 = {1,2,3}
s1.add(4)
s2 = {5,6}
s3 = s1.union(s2)
print(s3)
s3.remove(3)
print(s3)