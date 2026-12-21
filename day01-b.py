import json
from collections import Counter
result=1

with open("input.txt", "r") as file:
    nummers = [int(line.strip()) for line in file if line.strip()]

least_common = Counter(nummers).most_common()[:-4:-1]

for number, count in least_common:
    result *= number

print(nummers)
print(least_common)
print(result)