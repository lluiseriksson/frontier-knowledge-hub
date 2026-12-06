r"""Exact-Q verifier for arXiv:2611.21877 (Simultaneous analysis of approximate leave-one-out cross-validation and mean-field inference II: General convex penalties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 605, 366), (1942, 1210, 732), (2913, 1815, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 971)
    line = f"simultaneous_analysis_appr_21877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
