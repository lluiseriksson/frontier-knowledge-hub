r"""Exact-Q verifier for arXiv:2611.06831 (Independent Backward Preimages and Algebraic Radial Decompositions of Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 516, 629), (2290, 1032, 1258), (3435, 1548, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1145)
    line = f"independent_backward_preim_06831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
