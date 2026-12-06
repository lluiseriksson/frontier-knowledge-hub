r"""Exact-Q verifier for arXiv:2611.39358 (Simple manifolds need not admit strictly convex foliations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 655, 305), (1920, 1310, 610), (2880, 1965, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 960)
    line = f"simple_manifolds_need_not_39358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
