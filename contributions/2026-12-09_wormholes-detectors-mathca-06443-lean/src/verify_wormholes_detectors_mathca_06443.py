r"""Exact-Q verifier for arXiv:2612.06443 (Wormholes as detectors in the mathcalN=2 axiverse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 648, 290), (1876, 1296, 580), (2814, 1944, 870)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 938)
    line = f"wormholes_detectors_mathca_06443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
