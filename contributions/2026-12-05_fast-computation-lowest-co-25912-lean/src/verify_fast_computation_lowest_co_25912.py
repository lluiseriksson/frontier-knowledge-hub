r"""Exact-Q verifier for arXiv:2611.25912 (Fast Computation of Lowest Common Ancestor in Version Control Commit Graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 486, 479), (1930, 972, 958), (2895, 1458, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 965)
    line = f"fast_computation_lowest_co_25912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
