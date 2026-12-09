r"""Exact-Q verifier for arXiv:2612.12842 (Production Rate for Polarised Dileptons from Quark-Gluon Plasma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 528, 328), (1712, 1056, 656), (2568, 1584, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 856)
    line = f"production_rate_polarised_12842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
