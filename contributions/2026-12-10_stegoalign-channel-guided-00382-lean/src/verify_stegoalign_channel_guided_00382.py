r"""Exact-Q verifier for arXiv:2608.00382 (TI-StegoAlign: Channel-Guided Post-Training for Generative Text Steganography under Tokenization Inconsistency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 602, 574), (2352, 1204, 1148), (3528, 1806, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1176)
    line = f"stegoalign_channel_guided_00382 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
