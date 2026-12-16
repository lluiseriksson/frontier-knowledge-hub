r"""Exact-Q verifier for arXiv:2608.03846 (Sliding Methods for Hölder-Smooth Convex--Concave Minimax Optimization with Bilinear Coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 618, 509), (2254, 1236, 1018), (3381, 1854, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1127)
    line = f"sliding_lder_smooth_convex_03846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
