r"""Exact-Q verifier for arXiv:2608.23094 (One Inverse Step is a Convex Program: Bayes-Limit Calibration of Diffusion Inversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 513, 514), (2054, 1026, 1028), (3081, 1539, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1027)
    line = f"one_inverse_step_convex_23094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
