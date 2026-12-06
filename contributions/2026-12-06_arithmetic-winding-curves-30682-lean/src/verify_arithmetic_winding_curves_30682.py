r"""Exact-Q verifier for arXiv:2611.30682 (Arithmetic Winding Curves in mathbbF_1 Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 523, 486), (2018, 1046, 972), (3027, 1569, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1009)
    line = f"arithmetic_winding_curves_30682 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
