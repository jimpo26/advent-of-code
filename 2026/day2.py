with open("input2.txt", "r") as f:
    data = f.read()

pattern = "roygbv"

def part1(data):
    ptr = 0
    c = 0
    for i in range(len(data)):
        if data[i] == pattern[ptr]:
            c += 6
            continue
        for j in range(len(pattern)):
            if pattern[j] == data[i]:
                if j < ptr:
                    c += (len(pattern) - ptr + j)
                else:  # cannot be equal because of check at line 10
                    c += j - ptr
                ptr = j
    print(c)

def part2(data: str):
    part1(sorted(data, key=lambda x: 6 if pattern.index(x) == 0 else pattern.index(x), reverse=True))

part1(data)
part2(data)