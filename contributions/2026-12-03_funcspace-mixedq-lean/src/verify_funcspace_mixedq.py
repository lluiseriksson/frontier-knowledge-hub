"""Exact-Q verifier for arXiv:2612.03270 (Function-space mixed-precision quantization bit-budget savings)."""
import hashlib

def main():
    l_hi, l_lo, b_hi, b_lo = 12, 20, 8, 4
    unif_bits = (l_hi + l_lo) * b_hi
    mixed_bits = l_hi * b_hi + l_lo * b_lo
    assert unif_bits - mixed_bits == l_lo * (b_hi - b_lo) == 80
    line = f"uniform_bits={unif_bits} mixed_bits={mixed_bits} saved_bits={unif_bits - mixed_bits}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
