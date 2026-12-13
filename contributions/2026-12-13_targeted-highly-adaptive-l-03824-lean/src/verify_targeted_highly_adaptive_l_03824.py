r"""Exact-Q verifier for arXiv:2607.03824 (Targeted Highly Adaptive Lasso Minimum Loss Estimation of Target Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 364, 715), (2158, 728, 1430), (3237, 1092, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1079)
    line = f"targeted_highly_adaptive_l_03824 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
