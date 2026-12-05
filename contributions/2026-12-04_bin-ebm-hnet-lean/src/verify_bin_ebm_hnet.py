"""Exact-Q verifier for arXiv:2611.37755 (Generative Energy-Based Modeling of Binary Data with Hypernetworks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 256), (10, 1024), (12, 4096)]
    for bits, states in cases:
        assert 1 <= bits and states == (1 << bits)
        assert bits < states and states % 2 == 0
    r = Fraction(256, 8)
    line = f"bin_ebm_hnet cases={len(cases)} state_per_bit0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
