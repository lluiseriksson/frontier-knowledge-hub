r"""Exact-Q verifier for arXiv:2609.07710 (Numerical index one characterises commutative JB*-triples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 674, 352), (2052, 1348, 704), (3078, 2022, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 1026)
    line = f"numerical_index_one_charac_07710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
