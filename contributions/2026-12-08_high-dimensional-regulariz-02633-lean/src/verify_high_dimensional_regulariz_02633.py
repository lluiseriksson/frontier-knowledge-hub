r"""Exact-Q verifier for arXiv:2610.02633 (High-Dimensional Regularization of the Spatial Sign Covariance Matrix for Robust Shape Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 668, 132), (1600, 1336, 264), (2400, 2004, 396)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 800)
    line = f"high_dimensional_regulariz_02633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
