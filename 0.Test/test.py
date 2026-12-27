from math import lcm

x = 3
a = 2 
b = 3
c = 5
#`Three sets: |A ∪ B ∪ C| = |A| + |B| + |C| − |A ∩ B| - |A ∩ C| - |B ∩ C| + |A ∩ B ∩ C|`

ab = lcm(a,b)
bc = lcm(b,c)
ac = lcm(a,c)
abc= lcm(a,b,c)

print((x//a)+(x//b)+(x//c)-(x//ab)-(x//bc)-(x//ac)+(x//abc))
