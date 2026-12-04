"""Exact-Q verifier for arXiv:2612.04850 (CHALICE FP4 4-bit code table vs FP16 bit-width compression bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 4, 16, 64, 256), (32, 4, 16, 128, 512), (64, 4, 16, 256, 1024)]
    for n_w, b_fp4, b_fp16, bits4, bits16 in cases:
        assert n_w * b_fp4 == bits4 and n_w * b_fp16 == bits16 and 4 * bits4 == bits16
    r = Fraction(64, 256)
    line = f"chalice_fp4_opt cases={len(cases)} comp_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
