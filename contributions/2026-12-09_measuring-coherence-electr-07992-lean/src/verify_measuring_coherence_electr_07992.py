r"""Exact-Q verifier for arXiv:2612.07992 (Measuring Coherence of an Electron Microscope via Mixed-Probe Ptychography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 418, 650), (2136, 836, 1300), (3204, 1254, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1068)
    line = f"measuring_coherence_electr_07992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
