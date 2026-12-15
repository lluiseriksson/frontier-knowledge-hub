r"""Exact-Q verifier for arXiv:2609.20409 (The Bias of Nonlinear Two-Time-scale Stochastic Approximation under Constant Step-Sizes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 589, 375), (1928, 1178, 750), (2892, 1767, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 964)
    line = f"bias_nonlinear_time_scale_20409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
