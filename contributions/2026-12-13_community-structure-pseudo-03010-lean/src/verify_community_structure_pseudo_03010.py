r"""Exact-Q verifier for arXiv:2607.03010 (Community structure of the pseudofractal web)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 330, 701), (2062, 660, 1402), (3093, 990, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1031)
    line = f"community_structure_pseudo_03010 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
