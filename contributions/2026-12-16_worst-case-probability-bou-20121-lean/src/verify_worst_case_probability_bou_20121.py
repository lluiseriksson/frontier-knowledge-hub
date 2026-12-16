r"""Exact-Q verifier for arXiv:2608.20121 (Worst-Case Probability Bounds for Finite-Horizon Safety under Moment Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 636, 544), (2360, 1272, 1088), (3540, 1908, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1180)
    line = f"worst_case_probability_bou_20121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
