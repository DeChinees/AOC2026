import json
from collections import Counter
result=1

with open("input.txt", "r") as file:
    nummers = [int(line.strip()) for line in file if line.strip()]

most_common = Counter(nummers).most_common(3)

for number, count in most_common:
    result *= number

print(nummers)
print(most_common)
print(result)