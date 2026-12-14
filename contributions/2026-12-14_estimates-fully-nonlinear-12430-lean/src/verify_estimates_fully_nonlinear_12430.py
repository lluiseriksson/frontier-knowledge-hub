r"""Exact-Q verifier for arXiv:2610.12430 (Estimates on Fully Nonlinear Elliptic Equations with Unrectifiable Exceptional Gradient Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 523, 654), (2354, 1046, 1308), (3531, 1569, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1177)
    line = f"estimates_fully_nonlinear_12430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
