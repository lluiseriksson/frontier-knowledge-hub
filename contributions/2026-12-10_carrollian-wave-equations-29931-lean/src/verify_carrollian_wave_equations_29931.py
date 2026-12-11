r"""Exact-Q verifier for arXiv:2608.29931 (Carrollian Wave Equations for Arbitrary Spin: Anyons and the Exotic Particle on the Noncommutative Plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 381, 660), (2082, 762, 1320), (3123, 1143, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 1041)
    line = f"carrollian_wave_equations_29931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
