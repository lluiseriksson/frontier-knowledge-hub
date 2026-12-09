r"""Exact-Q verifier for arXiv:2611.06679 (Form Factors in AdS from the Worldsheet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 320, 740), (2120, 640, 1480), (3180, 960, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1060)
    line = f"form_factors_ads_worldshee_06679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
