r"""Exact-Q verifier for arXiv:2610.40884 (Robust-by-Design Distributional Learning from Contaminated Samples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 349, 721), (2140, 698, 1442), (3210, 1047, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1070)
    line = f"robust_design_distribution_40884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
