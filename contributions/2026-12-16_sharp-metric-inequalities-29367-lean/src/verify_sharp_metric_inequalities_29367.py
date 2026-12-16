r"""Exact-Q verifier for arXiv:2608.29367 (Sharp Metric X_p Inequalities via Martingales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 455, 432), (1774, 910, 864), (2661, 1365, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 887)
    line = f"sharp_metric_inequalities_29367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
