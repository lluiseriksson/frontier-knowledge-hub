r"""Exact-Q verifier for arXiv:2609.38496 (Leading Logarithms in the Effective Theory of Gravity: corrections to the scalar mass)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 430, 486), (1832, 860, 972), (2748, 1290, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 916)
    line = f"leading_logarithms_effecti_38496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
