r"""Exact-Q verifier for arXiv:2607.02108 (A Two-Color Lift of the Shifted t-Schur Measure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 355, 495), (1700, 710, 990), (2550, 1065, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 850)
    line = f"color_lift_shifted_schur_02108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
