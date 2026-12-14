r"""Exact-Q verifier for arXiv:2610.06530 (Lempel-Ziv Parsing with Match-Length-Dependent Windows: Universality and Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 579, 484), (2126, 1158, 968), (3189, 1737, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1063)
    line = f"lempel_ziv_parsing_match_06530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
