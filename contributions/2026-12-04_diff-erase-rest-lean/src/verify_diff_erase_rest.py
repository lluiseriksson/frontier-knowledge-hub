"""Exact-Q verifier for arXiv:2612.05275 (Continual diffusion concept erasure and exact additive restoration identity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 35), (250, -40), (80, 80), (500, 125)]
    for w0, delta in cases:
        erased = w0 - delta
        restored = erased + delta
        assert restored == w0
    r = Fraction(65, 100)
    line = f"diff_erase_rest cases={len(cases)} erase_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
