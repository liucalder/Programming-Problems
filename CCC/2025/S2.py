s = input()
char = int(input())

def findletter():
    parts = []
    total = 0
    for i in range(len(s)):
        if s[i].isalpha():
            parts.append(s[i])
        elif s[i].isdigit():
            if i > 0 and s[i-1].isdigit():
                parts[-1] = parts[-1] + s[i]
            else:
                parts.append(s[i])
    for i in range(len(parts) // 2):
        total += int(parts[2 * i + 1])
    number = char % total
    for i in range(len(parts) // 2):
        number -= int(parts[2 * i + 1])
        if number < 0:
            print(parts[2 * i])
            return

findletter()
