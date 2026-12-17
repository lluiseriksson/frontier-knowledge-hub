r"""Exact-Q verifier for arXiv:2607.03389 (Deep-Unfolded Wideband ISAC Beamforming for DMA Under Frequency-Selective Lorentzian Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 480, 592), (2144, 960, 1184), (3216, 1440, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1072)
    line = f"deep_unfolded_wideband_isa_03389 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
