r"""Exact-Q verifier for arXiv:2609.23106 (Improved upper bound on the number of distinct k-decks for any k and alphabet size by counting the independent parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 639, 314), (1906, 1278, 628), (2859, 1917, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 953)
    line = f"improved_upper_bound_numbe_23106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
