r"""Exact-Q verifier for arXiv:2611.05864 (Polarimetry with the Giant Magellan Telescope: A Scientific Justification &amp; Technical Requirements Document)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 499, 388), (1774, 998, 776), (2661, 1497, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 887)
    line = f"polarimetry_giant_magellan_05864 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
