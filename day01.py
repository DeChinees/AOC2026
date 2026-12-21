import json
from collections import Counter
result=1

with open("input.txt", "r") as file:
    nummers = json.load(file)

most_common = Counter(nummers).most_common(3)

for number, count in most_common:
    result *= number

print(nummers)
print(most_common)
print(result)