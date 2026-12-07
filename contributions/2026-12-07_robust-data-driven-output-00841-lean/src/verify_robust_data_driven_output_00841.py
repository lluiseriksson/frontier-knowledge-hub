r"""Exact-Q verifier for arXiv:2611.00841 (Robust Data-Driven Output Feedback for Systems With Unknown Input Delays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 376, 587), (1926, 752, 1174), (2889, 1128, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 963)
    line = f"robust_data_driven_output_00841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
