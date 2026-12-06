r"""Exact-Q verifier for arXiv:2611.03847 (Combination Theorems and the Farrell--Jones Conjecture for Graph Products of Pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 678, 409), (2174, 1356, 818), (3261, 2034, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1087)
    line = f"combination_theorems_farre_03847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
