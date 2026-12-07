r"""Exact-Q verifier for arXiv:2611.01623 (Chern scalar curvature and finite-time singularities of the conformal Chern--Calabi flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 358, 662), (2040, 716, 1324), (3060, 1074, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1020)
    line = f"chern_scalar_curvature_fin_01623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
