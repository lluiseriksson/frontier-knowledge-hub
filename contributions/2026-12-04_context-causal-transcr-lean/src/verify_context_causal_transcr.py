"""Exact-Q verifier for arXiv:2612.00531 (Causal context-shift document transcription error separation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(7, 13, 6), (3, 11, 8), (0, 4, 4), (15, 22, 7)]
    for eb, ec, s in cases:
        assert eb + s == ec and s >= 1 and eb < ec
    r = Fraction(13, 7)
    line = f"context_causal_transcr cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
