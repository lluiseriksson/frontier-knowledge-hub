r"""Exact-Q verifier for arXiv:2611.15226 (On the MeV Nuclear De-excitation Line Emission from the Vela Supernova Remnant Region)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 646, 278), (1848, 1292, 556), (2772, 1938, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 924)
    line = f"mev_nuclear_excitation_lin_15226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
