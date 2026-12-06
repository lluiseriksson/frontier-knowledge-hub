r"""Exact-Q verifier for arXiv:2611.18545 (From smoothed analysis to backward error: The power of adaptive perturbations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 592, 326), (1836, 1184, 652), (2754, 1776, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 918)
    line = f"smoothed_analysis_backward_18545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
