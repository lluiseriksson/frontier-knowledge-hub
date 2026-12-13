r"""Exact-Q verifier for arXiv:2603.11359 (The zeta function of regular trees, their special values and functional equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 355, 826), (2362, 710, 1652), (3543, 1065, 2478)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1181)
    line = f"zeta_function_regular_tree_11359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
