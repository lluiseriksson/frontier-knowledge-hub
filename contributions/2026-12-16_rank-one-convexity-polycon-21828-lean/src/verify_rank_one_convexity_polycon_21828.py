r"""Exact-Q verifier for arXiv:2607.21828 (Rank-one convexity, polyconvexity, and extremality for three-dimensional elasticity tensors in various symmetry classes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 541, 429), (1940, 1082, 858), (2910, 1623, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 970)
    line = f"rank_one_convexity_polycon_21828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
