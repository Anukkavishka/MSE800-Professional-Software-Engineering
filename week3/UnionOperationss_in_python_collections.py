# union operations in python collections
set1 = {1, 2, 3}
set2 = {3, 4, 5}
union_set = set1.union(set2)
print("Union of set1 and set2:", union_set)

# alternative way using | operator
union_set_alt = set1 | set2
print("Union of set1 and set2 using | operator:", union_set_alt)

# symmetric difference using ^ operator
sym_diff_set = set1 ^ set2
print("Symmetric difference of set1 and set2 using ^ operator:", sym_diff_set)

# alternative way using symmetric_difference() method
sym_diff_set_alt = set1.symmetric_difference(set2)
print("Symmetric difference of set1 and set2 using symmetric_difference() method:", sym_diff_set_alt)

# intersection using & operator
intersect_set = set1 & set2
print("Intersection of set1 and set2 using & operator:", intersect_set)

# alternative way using intersection() method
intersect_set_alt = set1.intersection(set2)
print("Intersection of set1 and set2 using intersection() method:", intersect_set_alt)

# difference using - operator
diff_set = set1 - set2
print("Difference of set1 and set2 using - operator:", diff_set)

# alternative way using difference() method
diff_set_alt = set1.difference(set2)
print("Difference of set1 and set2 using difference() method:", diff_set_alt)