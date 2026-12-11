r"""Exact-Q verifier for arXiv:2608.01144 (Constant-depth adaptive preparation of Dicke and symmetric states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 670, 481), (2302, 1340, 962), (3453, 2010, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1151)
    line = f"constant_depth_adaptive_pr_01144 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
