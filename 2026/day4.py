from itertools import product

with open("2026/input4.txt", "r") as f:
    data = f.read().splitlines()

colors = "roygbv"

def part1():
    total = 0
    done = False
    for line in data:
        for i in range(1,len(line)+1):
            c = product(colors,repeat=i)
            for s in c:
                s = "".join(s)
                complete = s * ((len(line)//len(s))+1)
                ok = True
                for j in range(len(line)):
                    if line[j] == '?':
                        continue
                    if line[j] != complete[j]:
                        ok = False
                        break
                if ok:
                    total += len(s)
                    done = True
                    break
            if done:
                done = False
                break
    print(total)

def part2():
    d = "".join(data)

    for k in range(1,len(d)):
        starter = []
        for i in range(k):
            starter.append(d[i])
        ok = True
        for i in range(k,len(d),k):
            for c in range(len(starter)):
                if (i+c) >= len(d):
                    print(len(starter))
                    return
                if starter[c] == '?' and d[i+c] != '?':
                    starter[c] = d[i+c]
                if d[i+c] != '?' and d[i+c] != starter[c]:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            print(starter)
            break

#part1()
part2()