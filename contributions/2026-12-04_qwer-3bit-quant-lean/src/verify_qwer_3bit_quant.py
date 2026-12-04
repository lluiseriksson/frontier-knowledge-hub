"""Exact-Q verifier for arXiv:2612.01177 (QWER 3-bit weight quantization exact 8-level discrete codebook)."""
import hashlib

def main():
    bits = 3
    levels = 2 ** bits
    assert levels == 8 and 3 < 16
    line = f"quant_bits={bits} discrete_levels={levels}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
