# r o y g b v

# r -> v: 5
# v -> b: 5
# b -> g: 5
# g -> y: 5
# y -> o: 5
# o -> r: 5
order = {'r': 0, 'v': 1, 'b': 2, 'g': 3, 'y': 4, 'o': 5}

#        0,   1,   2,   3,   4,   5
rows = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

 # r,o,y,g,b,v
distances = \
 [[6,1,2,3,4,5], \
  [5,6,1,2,3,4], \
  [4,5,6,1,2,3], \
  [3,4,5,6,1,2], \
  [2,3,4,5,6,1], \
  [1,2,3,4,5,6]]  

# test1 = "vrvbvg" # 33
# test2 = "groovyyoyo" # 55
# test3 = "roygbvroygbvroygbv" # 103

travelled = 0
index = 0

with open("d02_fulminating_farmland.txt", "r", encoding = "utf-8") as file:
    raw_string = file.read()

sorted_string = "".join(sorted(raw_string, key = lambda ch: order.get(ch)))

print(f'{sorted_string}') # DEBUG

for c in sorted_string:
    x = rows[c]
    travelled += distances[index][x]
    index = x

print(f'{travelled}')