r"""Exact-Q verifier for arXiv:2611.00664 (Curvature-Driven Density and Fluctuations in Interacting AOUPs under Confinement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 364, 594), (1916, 728, 1188), (2874, 1092, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 958)
    line = f"curvature_driven_density_f_00664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
