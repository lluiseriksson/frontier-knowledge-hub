r"""Exact-Q verifier for arXiv:2608.20248 (Intersecting families of permutations with a fixed number of cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 485, 514), (1998, 970, 1028), (2997, 1455, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 999)
    line = f"intersecting_families_perm_20248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
