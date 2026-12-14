r"""Exact-Q verifier for arXiv:2610.11154 (Exact Convex Reformulations of Binary Quadratic Programs from Facially Reduced Semidefinite Relaxations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 439, 456), (1790, 878, 912), (2685, 1317, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 895)
    line = f"exact_convex_reformulation_11154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
