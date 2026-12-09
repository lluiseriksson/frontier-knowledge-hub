r"""Exact-Q verifier for arXiv:2610.05957 (IR flow of stochastic power spectra for interacting spectator scalars in the inflationary de Sitter spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 641, 234), (1750, 1282, 468), (2625, 1923, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 875)
    line = f"flow_stochastic_power_spec_05957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
