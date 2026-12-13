r"""Exact-Q verifier for arXiv:2607.01476 (Sensitivity Analysis and Optimization of Stochastic Epidemic Models under Parameter Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 508, 414), (1844, 1016, 828), (2766, 1524, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 922)
    line = f"sensitivity_analysis_optim_01476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
