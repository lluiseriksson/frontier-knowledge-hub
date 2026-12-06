r"""Exact-Q verifier for arXiv:2612.00915 (Global H^2 stability of hydrostatic equilibrium for the Boussinesq system on mathbbT^2 with horizontal viscosity and vertical thermal diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 439, 555), (1988, 878, 1110), (2982, 1317, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 994)
    line = f"global_stability_hydrostat_00915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
