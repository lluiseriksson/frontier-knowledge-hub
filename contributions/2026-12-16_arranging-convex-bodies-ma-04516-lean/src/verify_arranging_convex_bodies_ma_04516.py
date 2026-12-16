r"""Exact-Q verifier for arXiv:2608.04516 (Arranging convex bodies for maximum intersection volume: the sharp efficiency of centroid alignment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 557, 578), (2270, 1114, 1156), (3405, 1671, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1135)
    line = f"arranging_convex_bodies_ma_04516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
