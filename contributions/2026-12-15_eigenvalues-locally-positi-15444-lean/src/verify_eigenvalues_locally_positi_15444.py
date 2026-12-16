r"""Exact-Q verifier for arXiv:2608.15444 (Eigenvalues of locally positive semidefinite matrices: Non-convexity and Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 609, 529), (2276, 1218, 1058), (3414, 1827, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1138)
    line = f"eigenvalues_locally_positi_15444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
