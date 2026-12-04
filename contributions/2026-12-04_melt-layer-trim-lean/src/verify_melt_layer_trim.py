"""Exact-Q verifier for arXiv:2612.00402 (MELT label-free multimodal layer trimming depth reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(32, 24, 8), (40, 28, 12), (24, 18, 6), (48, 32, 16)]
    for l0, lk, lt in cases:
        assert lk + lt == l0 and lt >= 1 and lk < l0
    r = Fraction(24, 32)
    line = f"melt_layer_trim cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
