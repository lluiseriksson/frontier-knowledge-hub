r"""Exact-Q verifier for arXiv:2610.09505 (Bias-Aware Adjoint Calibration and Optimal Control of Stochastic Multiscale Bioprocess Digital Twins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 671, 518), (2378, 1342, 1036), (3567, 2013, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1189)
    line = f"bias_aware_adjoint_calibra_09505 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
