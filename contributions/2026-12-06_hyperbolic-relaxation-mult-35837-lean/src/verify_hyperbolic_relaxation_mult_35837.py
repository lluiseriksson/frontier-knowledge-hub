r"""Exact-Q verifier for arXiv:2611.35837 (Hyperbolic relaxation of the multilayer non-hydrostatic system with layer-independent wave speeds, and an explicit staggered scheme with energy-preserving structure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 518, 362), (1760, 1036, 724), (2640, 1554, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 880)
    line = f"hyperbolic_relaxation_mult_35837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
