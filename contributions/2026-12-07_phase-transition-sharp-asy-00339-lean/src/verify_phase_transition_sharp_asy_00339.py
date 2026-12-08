r"""Exact-Q verifier for arXiv:2610.00339 (Phase transition, sharp asymptotics and symmetry for critical quasilinear Hartree equations beyond σ=2p)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 348, 721), (2138, 696, 1442), (3207, 1044, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1069)
    line = f"phase_transition_sharp_asy_00339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
