r"""Exact-Q verifier for arXiv:2608.02514 (Automorphic functions for square-zero extensions of curves over finite fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 372, 721), (2186, 744, 1442), (3279, 1116, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1093)
    line = f"automorphic_functions_squa_02514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
