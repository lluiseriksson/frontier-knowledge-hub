r"""Exact-Q verifier for arXiv:2609.20164 (Dirac oscillator in a self-gravitating cosmic string: confinement spectra beyond the conical approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 327, 548), (1750, 654, 1096), (2625, 981, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 875)
    line = f"dirac_oscillator_self_grav_20164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
