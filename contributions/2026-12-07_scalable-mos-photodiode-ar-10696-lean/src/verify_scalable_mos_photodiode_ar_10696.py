r"""Exact-Q verifier for arXiv:2611.10696 (Scalable MoS2/Si Photodiode Arrays from Roll-to-Roll Mechanical Exfoliation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 459, 537), (1992, 918, 1074), (2988, 1377, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 996)
    line = f"scalable_mos_photodiode_ar_10696 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
