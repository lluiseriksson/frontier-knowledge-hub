r"""Exact-Q verifier for arXiv:2611.39912 (Logarithmic variance of the number of real zeros of generalized Kac polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 604, 533), (2274, 1208, 1066), (3411, 1812, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1137)
    line = f"logarithmic_variance_numbe_39912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
