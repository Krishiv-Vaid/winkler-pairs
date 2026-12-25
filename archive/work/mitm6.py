def level(s, back):
    frontier = {s}
    for t in range(11):
        nxt = set()
        for row in frontier:
            for j in range(0,10,2):
                a,b,c,d = row[j:j+4]
                if back:
                    if a < b and c < d and a < d:
                        nxt.add(row[:j]+(b,d,a,c)+row[j+4:])
                elif b > c and a > c and b > d:
                    nxt.add(row[:j]+(c,a,d,b)+row[j+4:])
        frontier = nxt
    return frontier
goal=tuple(range(1,13));x=level(goal[::-1],False);y=level(goal,True)
print(len(x),len(y),len(x&y))
