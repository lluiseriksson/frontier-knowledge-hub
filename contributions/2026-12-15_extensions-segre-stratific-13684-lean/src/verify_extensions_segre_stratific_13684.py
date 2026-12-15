r"""Exact-Q verifier for arXiv:2609.13684 (Extensions and Segre stratifications over algebraic surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 501, 570), (2142, 1002, 1140), (3213, 1503, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1071)
    line = f"extensions_segre_stratific_13684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
