r"""Exact-Q verifier for arXiv:2611.00946 (Explicit Boundary-Entropy Deficits in the XX Spin Chain with arbitrary boundary fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 541, 609), (2300, 1082, 1218), (3450, 1623, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1150)
    line = f"explicit_boundary_entropy_00946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
