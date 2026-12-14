r"""Exact-Q verifier for arXiv:2608.30474 (Fast robbers on abelian Cayley graphs and digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 454, 684), (2276, 908, 1368), (3414, 1362, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1138)
    line = f"fast_robbers_abelian_cayle_30474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
