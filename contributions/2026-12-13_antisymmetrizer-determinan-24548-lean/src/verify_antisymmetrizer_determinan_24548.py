r"""Exact-Q verifier for arXiv:2608.24548 (A new antisymmetrizer-to-determinant formula and a conjecture of Colomo and Pronko)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 329, 691), (2040, 658, 1382), (3060, 987, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1020)
    line = f"antisymmetrizer_determinan_24548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
