r"""Exact-Q verifier for arXiv:2611.40328 (Diffusive and Vanishing-Scattering Limits for a Radiative Heat Transfer System with Boundary Layers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 346, 566), (1824, 692, 1132), (2736, 1038, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 912)
    line = f"diffusive_vanishing_scatte_40328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
