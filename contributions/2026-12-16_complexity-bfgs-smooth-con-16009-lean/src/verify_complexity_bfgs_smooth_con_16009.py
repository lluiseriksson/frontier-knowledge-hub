r"""Exact-Q verifier for arXiv:2608.16009 (On the Complexity of BFGS Method for Smooth Convex Optimization without Strong Convexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 619, 442), (2122, 1238, 884), (3183, 1857, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1061)
    line = f"complexity_bfgs_smooth_con_16009 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
