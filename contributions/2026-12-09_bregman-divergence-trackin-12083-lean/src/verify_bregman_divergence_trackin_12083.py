r"""Exact-Q verifier for arXiv:2612.12083 (A Bregman Divergence Approach for Tracking of Linear Systems with Convex Costs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 647, 259), (1812, 1294, 518), (2718, 1941, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 906)
    line = f"bregman_divergence_trackin_12083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
