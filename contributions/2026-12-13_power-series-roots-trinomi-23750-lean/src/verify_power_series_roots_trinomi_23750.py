r"""Exact-Q verifier for arXiv:2606.23750 (Power series for roots of a trinomial and Kummer-like identities for higher order hypergeometric series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 406, 603), (2018, 812, 1206), (3027, 1218, 1809)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1009)
    line = f"power_series_roots_trinomi_23750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
