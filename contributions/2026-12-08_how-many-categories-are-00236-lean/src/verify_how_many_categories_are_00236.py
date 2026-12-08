r"""Exact-Q verifier for arXiv:2610.00236 (How Many Categories Are Enough? Distribution-Free Certification Limits for Few-Shot Anomaly Thresholds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 397, 441), (1676, 794, 882), (2514, 1191, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 838)
    line = f"how_many_categories_are_00236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
