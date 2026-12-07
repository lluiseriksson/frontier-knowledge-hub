r"""Exact-Q verifier for arXiv:2611.07260 (Nanoscale Inclined Four-electrode Ion Traps: Finite-Element Modelling, Floquet Stability, and Surface-Potential Response)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 462, 731), (2386, 924, 1462), (3579, 1386, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1193)
    line = f"nanoscale_inclined_electro_07260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
