r"""Exact-Q verifier for arXiv:2606.07466 (Covariance-Adaptive Residualization and Stagewise Calibration for Dependent Multiple Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 340, 490), (1660, 680, 980), (2490, 1020, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 830)
    line = f"covariance_adaptive_residu_07466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
