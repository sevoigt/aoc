"""
2026/02
"""

def dist(program):
    cur = 0
    dist = 0

    for i in program:
        if i < cur:
            dist += n-cur + i
        elif i > cur:
            dist += i - cur
        else:
            dist += n

        cur = i

    return dist


# part 1

m = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
n = 6

#p = "obbvb"     # 16
#p = "roygbv"    # 11
#p = "vbgyor"    # 30
#p = "vvvvvv"    # 35

with open("input.txt", 'r') as fid:
    p = fid.read().strip()

prg = [m[i] for i in p]

res1 = dist(prg)
print(res1)


# part 2

#p = "rybryb"    # 32
#p = "roygbvroygbvroygbv"    # 103

m["r"] = 6

prg = [m[i] for i in p]
prg.sort(reverse=True)

res2 = dist(prg)
print(res2)
