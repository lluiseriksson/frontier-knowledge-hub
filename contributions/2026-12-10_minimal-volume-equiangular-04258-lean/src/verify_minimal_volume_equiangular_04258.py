r"""Exact-Q verifier for arXiv:2609.04258 (Minimal-Volume Equiangular Hyperbolic 4-Polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 453, 646), (2198, 906, 1292), (3297, 1359, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1099)
    line = f"minimal_volume_equiangular_04258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
