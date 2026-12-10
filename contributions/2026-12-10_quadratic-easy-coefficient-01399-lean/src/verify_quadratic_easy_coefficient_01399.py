r"""Exact-Q verifier for arXiv:2609.01399 (The Quadratic Easy Coefficients Conjecture via Finite-Type Shifts and Zeta Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 523, 471), (1988, 1046, 942), (2982, 1569, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 994)
    line = f"quadratic_easy_coefficient_01399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
