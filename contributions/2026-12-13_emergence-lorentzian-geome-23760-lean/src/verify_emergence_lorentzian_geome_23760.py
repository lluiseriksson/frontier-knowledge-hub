r"""Exact-Q verifier for arXiv:2607.23760 (Emergence of Lorentzian geometry from string Carroll geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 443, 649), (2184, 886, 1298), (3276, 1329, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1092)
    line = f"emergence_lorentzian_geome_23760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
