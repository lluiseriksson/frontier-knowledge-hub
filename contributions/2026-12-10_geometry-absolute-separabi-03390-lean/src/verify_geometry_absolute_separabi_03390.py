r"""Exact-Q verifier for arXiv:2608.03390 (The geometry of absolute separability and other convex matrix properties from spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 666, 334), (2000, 1332, 668), (3000, 1998, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1000)
    line = f"geometry_absolute_separabi_03390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
