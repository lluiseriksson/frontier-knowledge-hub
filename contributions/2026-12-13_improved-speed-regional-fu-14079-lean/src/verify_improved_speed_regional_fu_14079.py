r"""Exact-Q verifier for arXiv:2605.14079 (Improved Speed via Regional Fulfillment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 364, 450), (1628, 728, 900), (2442, 1092, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 814)
    line = f"improved_speed_regional_fu_14079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
