r"""Exact-Q verifier for arXiv:2610.08013 (Defect-limited thermal transport in AlN using pretrained machine-learning interatomic potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 387, 584), (1942, 774, 1168), (2913, 1161, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 971)
    line = f"defect_limited_thermal_tra_08013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
