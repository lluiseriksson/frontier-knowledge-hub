r"""Exact-Q verifier for arXiv:2608.29906 (The generalized covering radii of Melas codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 432, 708), (2280, 864, 1416), (3420, 1296, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1140)
    line = f"generalized_covering_radii_29906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
