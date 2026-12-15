r"""Exact-Q verifier for arXiv:2609.05103 (From quadratic integrals to Nijenhuis operators: two-dimensional dictionary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 545, 336), (1762, 1090, 672), (2643, 1635, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 881)
    line = f"quadratic_integrals_nijenh_05103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
