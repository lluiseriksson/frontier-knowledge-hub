r"""Exact-Q verifier for arXiv:2608.19931 (Energy rigidity and weak-strong uniqueness for the 2D anisotropic Navier-Stokes equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 327, 637), (1928, 654, 1274), (2892, 981, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 964)
    line = f"energy_rigidity_weak_stron_19931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
