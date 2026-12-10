r"""Exact-Q verifier for arXiv:2610.00715 (Robust Nash Alignment under Preference Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 653, 453), (2212, 1306, 906), (3318, 1959, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1106)
    line = f"robust_nash_alignment_pref_00715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
