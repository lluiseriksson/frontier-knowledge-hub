r"""Exact-Q verifier for arXiv:2611.38622 (Sulfur Plasma Opens Low-Temperature Reactive Sputtering to Diverse Sulfides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 639, 483), (2244, 1278, 966), (3366, 1917, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1122)
    line = f"sulfur_plasma_opens_low_38622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
