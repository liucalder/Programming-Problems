# First 5/15 marks

N, M, Q = map(int, input().split())
values = [[] for i in range (M+1)]
values_largest = []
values_second_largest = []

for i in range(N):
    colour, prettiness = map(int, input().split())
    values[colour].append(prettiness)
for colour in range (1, M+1):
    values[colour].sort(reverse=True)
for colour in range (1, M+1):
    values_largest.append(values[colour][0])
    if len(values[colour]) >= 2:
         values_second_largest.append(values[colour][1])
values_largest.sort()
values_second_largest.sort()
if len(values_second_largest) > 0:
    if values_second_largest[-1] > values_largest[0]:
        values_largest[0] = values_second_largest[-1]

print(sum(values_largest))
