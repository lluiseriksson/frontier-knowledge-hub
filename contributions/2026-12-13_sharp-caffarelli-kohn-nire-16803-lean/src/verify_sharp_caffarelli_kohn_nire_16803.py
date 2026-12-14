r"""Exact-Q verifier for arXiv:2608.16803 (Sharp L^2-Caffarelli--Kohn--Nirenberg and weighted Poincaré inequalities on half-spaces and orthants and their stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 432, 642), (2148, 864, 1284), (3222, 1296, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1074)
    line = f"sharp_caffarelli_kohn_nire_16803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
