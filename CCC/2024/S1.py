
import sys
input = sys.stdin.readline

N = int(input())
table = []
sightings = 0
for i in range(N):
    a = int(input())
    table.append(a)


for i in range(0, len(table)//2):
    if table[i] == table[i+(len(table)//2)]:
        sightings += 2

print(sightings)