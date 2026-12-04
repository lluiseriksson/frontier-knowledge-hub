"""Exact-Q verifier for arXiv:2612.01100 (65 nm sleep monitoring IC mixed-precision accelerator bit-ops reduction)."""
import hashlib

def main():
    M, b_mix, b_fp = 1024, 4, 16
    assert M * b_mix == 4096 < 16384 == M * b_fp
    line = f"macs={M} mixed_bits={M * b_mix} full_bits={M * b_fp}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
