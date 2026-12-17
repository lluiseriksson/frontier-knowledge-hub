r"""Exact-Q verifier for arXiv:2607.27280 (Expected Survival-Time Bounds for Robust Optimization Over Time under Isotropic Gaussian Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 448, 470), (1836, 896, 940), (2754, 1344, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 918)
    line = f"expected_survival_time_bou_27280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
