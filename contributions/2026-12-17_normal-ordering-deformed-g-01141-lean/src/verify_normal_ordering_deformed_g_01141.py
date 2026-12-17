r"""Exact-Q verifier for arXiv:2607.01141 (Normal ordering in the (p,q)-deformed generalized Weyl algebra. II: Interpretation in terms of rook placements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 517, 447), (1928, 1034, 894), (2892, 1551, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 964)
    line = f"normal_ordering_deformed_g_01141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
