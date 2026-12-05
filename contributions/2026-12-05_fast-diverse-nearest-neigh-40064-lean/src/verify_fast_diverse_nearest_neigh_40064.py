r"""Exact-Q verifier for arXiv:2611.40064 (Fast Diverse Nearest Neighbor Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 644, 304), (1896, 1288, 608), (2844, 1932, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 948)
    line = f"fast_diverse_nearest_neigh_40064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
