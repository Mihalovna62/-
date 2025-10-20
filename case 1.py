def minmax(mass):
    if not mass: return 0
    return sum(x for x in A[min(mass.index(min(mass)), mass.index(max(mass))) + 1:max(mass.index(min(mass)), mass.index(max(mass)))] if x < 0)
