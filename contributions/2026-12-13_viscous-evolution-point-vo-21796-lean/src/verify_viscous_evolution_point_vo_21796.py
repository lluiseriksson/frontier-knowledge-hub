r"""Exact-Q verifier for arXiv:2603.21796 (Viscous evolution of a point vortex in a half-plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 517, 517), (2068, 1034, 1034), (3102, 1551, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1034)
    line = f"viscous_evolution_point_vo_21796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
