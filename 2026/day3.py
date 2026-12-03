from itertools import combinations

with open("2026/input3.txt", "r") as f:
    data = f.read().splitlines()

def part1():
    s = set()
    for i in range(len(data)):
        points = []
        for j in range(len(data)):
            if data[i][j] == '#':
                points.append((i,j))
        points = combinations(points, 2)
        for t in points: 
            first = t[0][1]
            second = t[1][1]
            distance = second-first
            if len(data) > i+distance and data[i+distance][first] == '#' and data[i+distance][second] == '#':
                s.add((i+first,i+second,i+distance+first,i+distance+second))
    print(len(s))


def check_grid_safe(grid, r, c):
  rows = len(grid)
  cols = len(grid[0])
  return 0 <= r < rows and 0 <= c < cols

def found_two(data, p, p2, dx, dy):
    points = []
    offset = [(dy, -dx), (-dy, dx)]
    for o in offset:
        if not check_grid_safe(data,p[0]+o[0],p[1]+o[1]):
            continue
        if not data[p[0]+o[0]][p[1]+o[1]] == '#':
            continue
        if not check_grid_safe(data,p2[0]+o[0],p2[1]+o[1]):
            continue
        if not data[p2[0]+o[0]][p2[1]+o[1]] == '#':
            continue
        # one square
        points.append((p,p2,(p[0]+o[0],p[1]+o[1]),(p2[0]+o[0],p2[1]+o[1])))
    
    return points

def part2():
    s = set()

    points = []
    for i in range(len(data)):
        for j in range(len(data)):
            if data[i][j] == '#':
                points.append((i,j))
    points = combinations(points, 2)
    for t in points: 
        first = t[0]
        second = t[1]
        dx,dy = second[0]-first[0],second[1]-first[1]
        squares = found_two(data, first, second, dx, dy)
        for square in squares:
            s.add(tuple(sorted(square)))
    print(len(s))

part1()
part2()