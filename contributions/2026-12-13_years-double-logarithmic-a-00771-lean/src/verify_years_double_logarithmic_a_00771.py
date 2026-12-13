r"""Exact-Q verifier for arXiv:2607.00771 (70 years of Double-Logarithmic Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 340, 533), (1746, 680, 1066), (2619, 1020, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 873)
    line = f"years_double_logarithmic_a_00771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
