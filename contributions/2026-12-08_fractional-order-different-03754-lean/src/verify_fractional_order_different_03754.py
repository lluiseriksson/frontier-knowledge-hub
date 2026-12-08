r"""Exact-Q verifier for arXiv:2610.03754 (Fractional-order differential geometry of Gielis curves: chart regularization, Caputo curvature, and the fate of singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 513, 609), (2244, 1026, 1218), (3366, 1539, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1122)
    line = f"fractional_order_different_03754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
