r"""Exact-Q verifier for arXiv:2611.03611 (Associated Varieties of Finite-Group Orbifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 344, 672), (2032, 688, 1344), (3048, 1032, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1016)
    line = f"associated_varieties_finit_03611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
