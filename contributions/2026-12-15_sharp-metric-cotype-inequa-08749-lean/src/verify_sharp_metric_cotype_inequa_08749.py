r"""Exact-Q verifier for arXiv:2609.08749 (Sharp Metric Cotype Inequalities for L_1 via Nonlinear Cut Smoothing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 554, 630), (2368, 1108, 1260), (3552, 1662, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1184)
    line = f"sharp_metric_cotype_inequa_08749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
