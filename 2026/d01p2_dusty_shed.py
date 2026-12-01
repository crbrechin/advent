from collections import Counter
import math

equipment = Counter()

with open("d01_dusty_shed.txt", "r", encoding = "utf-8") as file:
    for line in file:
        equipment[line] += 1

print(math.prod(int(item) for item, count in equipment.most_common()[-3:]))
