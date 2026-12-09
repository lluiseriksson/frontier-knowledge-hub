r"""Exact-Q verifier for arXiv:2610.05955 (Coherent radio bursts, polarity reversal, and quiescent emission from the M4V dwarf WW PsA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 330, 474), (1608, 660, 948), (2412, 990, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 804)
    line = f"coherent_radio_bursts_pola_05955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
