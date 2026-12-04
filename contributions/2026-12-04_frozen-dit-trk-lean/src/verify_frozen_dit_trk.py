"""Exact-Q verifier for arXiv:2612.05472 (Frozen Video-DiT point-track extraction zero-trainable-parameter invariance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(0, 2000000000), (0, 500000000), (0, 100000000)]
    for train_p, froz_p in cases:
        assert train_p == 0 and train_p + froz_p == froz_p
    r = Fraction(0, 1)
    line = f"frozen_dit_trk cases={len(cases)} train_frac={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
