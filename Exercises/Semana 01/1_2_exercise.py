s = "racecar"
t = "carrace"

counterS = {}
counterT = {}

for i in range(len(s)):
    counterS[s[i]] = counterS.get(s[i], 0) + 1
    counterT[t[i]] = counterT.get(t[i], 0) + 1


for c in counterS:
    if counterS[c] !=counterT.get(c,0):
        print(False)


print(True)