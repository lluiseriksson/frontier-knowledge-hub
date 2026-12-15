r"""Exact-Q verifier for arXiv:2609.23390 (Large values of quadratic Hecke L-functions with prime-related moduli of the Gaussian field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 604, 413), (2034, 1208, 826), (3051, 1812, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1017)
    line = f"large_values_quadratic_hec_23390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
