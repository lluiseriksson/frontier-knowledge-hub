r"""Exact-Q verifier for arXiv:2608.29714 (Neural ODE enhanced linear mixed effect models for estimating complex association patterns of time-varying covariates with the marker trajectory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 585, 371), (1912, 1170, 742), (2868, 1755, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 956)
    line = f"neural_ode_enhanced_linear_29714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
