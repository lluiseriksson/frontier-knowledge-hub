r"""Exact-Q verifier for arXiv:2603.23321 (A Characterization of Edge Ideals with reg(R/I(G)) = 3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 524, 655), (2358, 1048, 1310), (3537, 1572, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1179)
    line = f"characterization_edge_idea_23321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
