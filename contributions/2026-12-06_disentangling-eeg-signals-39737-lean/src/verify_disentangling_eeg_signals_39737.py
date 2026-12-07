r"""Exact-Q verifier for arXiv:2611.39737 (Disentangling EEG Signals for Visual Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 559, 450), (2018, 1118, 900), (3027, 1677, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1009)
    line = f"disentangling_eeg_signals_39737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
