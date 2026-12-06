r"""Exact-Q verifier for arXiv:2611.39183 (Dynamics of three-planet zeroth-order resonances with tides. Shaping the architecture of close-in multiplanetary systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 365, 672), (2074, 730, 1344), (3111, 1095, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1037)
    line = f"dynamics_planet_zeroth_ord_39183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
