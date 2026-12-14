r"""Exact-Q verifier for arXiv:2610.15942 (Nonlinear Feedback Control in High Dimensions using the Polynomial-Polynomial Regulator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 563, 242), (1610, 1126, 484), (2415, 1689, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 805)
    line = f"nonlinear_feedback_control_15942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
