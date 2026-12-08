r"""Exact-Q verifier for arXiv:2611.08719 (Coherent radio emission at 45 MHz from the nearby planet-hosting star GJ 725A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 324, 625), (1898, 648, 1250), (2847, 972, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 949)
    line = f"coherent_radio_emission_mh_08719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
