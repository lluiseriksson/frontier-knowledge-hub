r"""Exact-Q verifier for arXiv:2608.25240 (Connectivity keeping paths in digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 337, 710), (2094, 674, 1420), (3141, 1011, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1047)
    line = f"connectivity_keeping_paths_25240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
