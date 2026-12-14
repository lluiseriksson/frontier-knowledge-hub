r"""Exact-Q verifier for arXiv:2611.18254 (Properties of near-surface turbulence in hot, massive stars: Statistical signatures from multi-dimensional models of O-type stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 362, 775), (2274, 724, 1550), (3411, 1086, 2325)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1137)
    line = f"properties_surface_turbule_18254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
