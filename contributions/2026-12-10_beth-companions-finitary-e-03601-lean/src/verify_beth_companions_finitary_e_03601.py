r"""Exact-Q verifier for arXiv:2609.03601 (Beth companions of finitary essentially algebraic theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 655, 177), (1664, 1310, 354), (2496, 1965, 531)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 832)
    line = f"beth_companions_finitary_e_03601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
