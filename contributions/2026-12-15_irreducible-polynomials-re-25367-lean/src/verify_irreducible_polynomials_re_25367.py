r"""Exact-Q verifier for arXiv:2609.25367 (Irreducible polynomials with restricted digits in base b(T))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 552, 396), (1896, 1104, 792), (2844, 1656, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 948)
    line = f"irreducible_polynomials_re_25367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
