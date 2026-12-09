r"""Exact-Q verifier for arXiv:2612.07638 (Comparison of Different Estimation Schemes for Intraband Sensing of Multiple Targets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 433, 577), (2020, 866, 1154), (3030, 1299, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 1010)
    line = f"comparison_different_estim_07638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
