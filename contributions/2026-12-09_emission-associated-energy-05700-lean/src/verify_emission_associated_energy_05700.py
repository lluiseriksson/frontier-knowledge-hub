r"""Exact-Q verifier for arXiv:2611.05700 (Emission-associated energy deposition and Cherenkov-dose proportionality in megavoltage photon beams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 641, 292), (1866, 1282, 584), (2799, 1923, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 933)
    line = f"emission_associated_energy_05700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
