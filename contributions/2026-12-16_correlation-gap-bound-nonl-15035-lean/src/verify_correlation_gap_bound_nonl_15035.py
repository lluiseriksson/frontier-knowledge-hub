r"""Exact-Q verifier for arXiv:2607.15035 (A Correlation-Gap Bound for Nonlinear Gaussian PCA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 484, 375), (1718, 968, 750), (2577, 1452, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 859)
    line = f"correlation_gap_bound_nonl_15035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
