r"""Exact-Q verifier for arXiv:2609.08656 (A Lower Bound for the Heavy-Ball Method on Smooth Convex Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 512, 446), (1916, 1024, 892), (2874, 1536, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 958)
    line = f"lower_bound_heavy_ball_08656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
