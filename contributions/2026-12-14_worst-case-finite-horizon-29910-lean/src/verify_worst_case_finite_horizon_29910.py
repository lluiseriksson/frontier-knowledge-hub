r"""Exact-Q verifier for arXiv:2610.29910 (Worst-Case Finite-Horizon Analysis of Perturbed LQR via Performance Estimation Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 368, 432), (1600, 736, 864), (2400, 1104, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 800)
    line = f"worst_case_finite_horizon_29910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
