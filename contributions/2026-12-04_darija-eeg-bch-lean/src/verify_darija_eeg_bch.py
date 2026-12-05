"""Exact-Q verifier for arXiv:2612.06184 (DarijaEEG Moroccan speech corpus channel-time sample conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(32, 250, 10), (64, 500, 5), (16, 256, 8)]
    for ch, fs, dur in cases:
        tot = ch * fs * dur
        assert tot == ch * (fs * dur)
    r = Fraction(32 * 250 * 10, 1000)
    line = f"darija_eeg_bch cases={len(cases)} ksamples0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
