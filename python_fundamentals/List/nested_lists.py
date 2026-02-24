#nested lists - list within another list

l1 = [2,4,6]
l2 = [3,5,7]

l1.append(l2)
#[2,4,6,[3,5,7]]
# print(l1)

# print(l1[2])
# print(l1[3])
print(l1[3][1]) 