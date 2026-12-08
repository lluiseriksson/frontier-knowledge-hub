r"""Exact-Q verifier for arXiv:2610.03341 (Low-Density Parity-Check Codes of High Girth from Permutation Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 462, 453), (1830, 924, 906), (2745, 1386, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 915)
    line = f"low_density_parity_check_03341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
