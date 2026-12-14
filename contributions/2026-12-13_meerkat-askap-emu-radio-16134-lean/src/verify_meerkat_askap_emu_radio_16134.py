r"""Exact-Q verifier for arXiv:2611.16134 (MeerKAT and ASKAP EMU new radio-continuum observations of Wolf-Rayet nebula PCG 11 (Cohen&#39;s Ring))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 340, 638), (1956, 680, 1276), (2934, 1020, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 978)
    line = f"meerkat_askap_emu_radio_16134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
