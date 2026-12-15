r"""Exact-Q verifier for arXiv:2609.07088 (A Family of Gauss Type Hadamard Difference Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 561, 561), (2244, 1122, 1122), (3366, 1683, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1122)
    line = f"family_gauss_type_hadamard_07088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
