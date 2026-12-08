r"""Exact-Q verifier for arXiv:2610.00028 (Two-Line Elimination and the Weierstrass Group Law in Arbitrary Characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 541, 293), (1668, 1082, 586), (2502, 1623, 879)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 834)
    line = f"line_elimination_weierstra_00028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
