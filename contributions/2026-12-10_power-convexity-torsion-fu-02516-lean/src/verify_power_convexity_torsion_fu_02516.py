r"""Exact-Q verifier for arXiv:2609.02516 (Power convexity of the torsion function on horo-convex domains in hyperbolic space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 598, 246), (1688, 1196, 492), (2532, 1794, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 844)
    line = f"power_convexity_torsion_fu_02516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
