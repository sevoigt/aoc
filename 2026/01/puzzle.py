"""
2026/01
"""

fn = 'input.txt'

# part 1

with open(fn, 'r') as f:
    n = [int(i) for i in f]

c = {i:n.count(i) for i in set(n)}
cs = sorted(c.items(), key=lambda x: x[1])

r1 = cs[-1][0]*cs[-2][0]*cs[-3][0]
print(r1)


# part 2

r2 = cs[0][0]*cs[1][0]*cs[2][0]
print(r2)
