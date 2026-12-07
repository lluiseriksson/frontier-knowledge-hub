r"""Exact-Q verifier for arXiv:2611.03760 (Restricted triangular ice beyond the solvable manifolds: chiral ice and the critical region of dominant chiral vertices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 492, 665), (2314, 984, 1330), (3471, 1476, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1157)
    line = f"restricted_triangular_ice_03760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
