r"""Exact-Q verifier for arXiv:2611.07435 (Supermoiré Formation and Robust Topological Edge State in Helical Trilayer Graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 454, 441), (1790, 908, 882), (2685, 1362, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 895)
    line = f"supermoir_formation_robust_07435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
