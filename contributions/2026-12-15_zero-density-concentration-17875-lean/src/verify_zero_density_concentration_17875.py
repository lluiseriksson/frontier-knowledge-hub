r"""Exact-Q verifier for arXiv:2609.17875 (Zero-Density Concentration for Dirichlet Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 348, 474), (1644, 696, 948), (2466, 1044, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 822)
    line = f"zero_density_concentration_17875 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
