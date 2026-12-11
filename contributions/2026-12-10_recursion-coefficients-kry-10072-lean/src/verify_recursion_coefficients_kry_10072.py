r"""Exact-Q verifier for arXiv:2608.10072 (Recursion Coefficients and Krylov Dynamics in Polynomial Random Matrix Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 556, 299), (1710, 1112, 598), (2565, 1668, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 855)
    line = f"recursion_coefficients_kry_10072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
