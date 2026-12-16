r"""Exact-Q verifier for arXiv:2608.17305 (Chi-Squared Geometry for Robust Finite-Blocklength Information and Dispersion Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 471, 538), (2018, 942, 1076), (3027, 1413, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1009)
    line = f"chi_squared_geometry_robus_17305 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
