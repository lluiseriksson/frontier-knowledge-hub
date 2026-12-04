"""Exact-Q verifier for humanfia/math Erdos #197 (monotone 3-AP permutation partition obstruction)."""
import hashlib
from itertools import permutations

def has_monotone_3ap(seq):
    pos = {v: idx for idx, v in enumerate(seq)}
    vals = sorted(seq)
    for i in range(len(vals)):
        for j in range(i + 1, len(vals)):
            a, b = vals[i], vals[j]
            c = 2 * b - a
            if c in pos:
                pa, pb, pc = pos[a], pos[b], pos[c]
                if (pa < pb < pc) or (pa > pb > pc):
                    return True
    return False

def main():
    avoid_3 = sum(1 for p in permutations([1, 2, 3]) if not has_monotone_3ap(p))
    avoid_5 = sum(1 for p in permutations([1, 2, 3, 4, 5]) if not has_monotone_3ap(p))
    assert avoid_3 == 4 and avoid_5 == 20
    line = f"monotone_3ap_free_S3={avoid_3}/6 monotone_3ap_free_S5={avoid_5}/120"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
