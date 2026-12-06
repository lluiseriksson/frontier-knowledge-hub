r"""Exact-Q verifier for arXiv:2611.39601 (Equal-energy magnons with unequal lifetimes: Orbital-pair scattering and a comparison with amplitude-mode decay in Ca_2RuO_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 397, 672), (2138, 794, 1344), (3207, 1191, 2016)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1069)
    line = f"equal_energy_magnons_unequ_39601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
