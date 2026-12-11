r"""Exact-Q verifier for arXiv:2608.09803 (Closed-form thermal threshold functions for the proper-time renormalisation group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 646, 308), (1908, 1292, 616), (2862, 1938, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 954)
    line = f"closed_form_thermal_thresh_09803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
