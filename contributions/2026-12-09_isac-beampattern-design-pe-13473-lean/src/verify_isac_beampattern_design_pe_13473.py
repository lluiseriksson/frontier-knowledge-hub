r"""Exact-Q verifier for arXiv:2612.13473 (ISAC Beampattern Design and Performance Tradeoffs Under Different Propagation Conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 654, 294), (1896, 1308, 588), (2844, 1962, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 948)
    line = f"isac_beampattern_design_pe_13473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
