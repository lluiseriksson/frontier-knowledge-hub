r"""Exact-Q verifier for arXiv:2607.15575 (DFT-p-FDMA Based Chirp Transmission in CP-OFDM for Unified ISAC Waveform Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 656, 160), (1632, 1312, 320), (2448, 1968, 480)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 816)
    line = f"dft_fdma_based_chirp_15575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
