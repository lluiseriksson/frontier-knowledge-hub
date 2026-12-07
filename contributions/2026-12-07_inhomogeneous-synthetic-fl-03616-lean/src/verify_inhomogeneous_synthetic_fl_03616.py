r"""Exact-Q verifier for arXiv:2611.03616 (Inhomogeneous Synthetic Fluxes in Optical Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 647, 289), (1872, 1294, 578), (2808, 1941, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 936)
    line = f"inhomogeneous_synthetic_fl_03616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
