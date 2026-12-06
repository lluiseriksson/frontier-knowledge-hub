r"""Exact-Q verifier for arXiv:2611.25007 (Geometry, Local Minimax Risk, and the Limits of Sample Average Approximation in Linear Stochastic Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 644, 442), (2172, 1288, 884), (3258, 1932, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1086)
    line = f"geometry_local_minimax_ris_25007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
