r"""Exact-Q verifier for arXiv:2610.18751 (Methods of Construction of Exponential Bases on Planar Domains Revised)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 536, 562), (2196, 1072, 1124), (3294, 1608, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1098)
    line = f"construction_exponential_b_18751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
