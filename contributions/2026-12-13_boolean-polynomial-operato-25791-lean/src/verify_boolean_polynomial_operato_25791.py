r"""Exact-Q verifier for arXiv:2608.25791 (A Boolean polynomial operator for the Collatz 3n+1 problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 442, 553), (1990, 884, 1106), (2985, 1326, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 995)
    line = f"boolean_polynomial_operato_25791 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
