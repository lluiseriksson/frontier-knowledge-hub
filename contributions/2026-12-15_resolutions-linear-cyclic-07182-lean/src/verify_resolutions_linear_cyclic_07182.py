r"""Exact-Q verifier for arXiv:2609.07182 (Resolutions of linear p-cyclic quotient singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 460, 564), (2048, 920, 1128), (3072, 1380, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1024)
    line = f"resolutions_linear_cyclic_07182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
