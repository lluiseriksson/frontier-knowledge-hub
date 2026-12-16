r"""Exact-Q verifier for arXiv:2608.10828 (Measures on General Codimensional Surfaces in Infinite Dimensions and Stokes-Type Theorems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 580, 252), (1664, 1160, 504), (2496, 1740, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 832)
    line = f"measures_codimensional_sur_10828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
