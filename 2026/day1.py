with open("input1.txt", "r") as f:
    data = f.read().splitlines()

def resolve(o):
    d = dict()
    for l in data:
        if l not in d:
            d[l] = 1
        else:
            d[l] += 1
    
    sorted_d = {k: v for k, v in sorted(d.items(), key=lambda item: item[1], reverse=o)}
    tot = 1
    for i, k in enumerate(sorted_d):
        if i == 3:
            break
        tot *= int(k)
    print(tot)    

def part1():
    resolve(True)
    

def part2():
    resolve(False)
    

part1()
part2()