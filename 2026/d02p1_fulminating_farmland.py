#             0,   1,   2,   3,   4,   5 
rows = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

 # r,o,y,g,b,v
distances = \
 [[6,1,2,3,4,5], \
  [5,6,1,2,3,4], \
  [4,5,6,1,2,3], \
  [3,4,5,6,1,2], \
  [2,3,4,5,6,1], \
  [1,2,3,4,5,6]]  
  
 
# test1 = "roygbv" # 11
# test2 = "vbgyor" # 30
# test3 = "vvvvvv" # 35

travelled = 0
index = 0
with open("d02_fulminating_farmland.txt", "r", encoding = "utf-8") as file:
    for line in file:
        for c in line:
            x = rows[c]
            travelled += distances[index][x]
            index = x

print(f'{travelled}')