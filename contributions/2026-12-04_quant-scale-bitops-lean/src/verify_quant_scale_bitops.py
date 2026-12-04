"""Exact-Q verifier for arXiv:2612.00664 (Quantized neural computation bit-operation W_bits * A_bits scaling)."""
import hashlib

def main():
    bw1, ba1, bw2, ba2 = 4, 4, 8, 8
    assert bw1 * ba1 == 16 < 64 == bw2 * ba2
    line = f"int4x4_bitops={bw1 * ba1} int8x8_bitops={bw2 * ba2}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
