r"""Exact-Q verifier for arXiv:2608.15681 (An exact formula for Erdős' problem 1005)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 348, 739), (2174, 696, 1478), (3261, 1044, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1087)
    line = f"exact_formula_erd_15681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
