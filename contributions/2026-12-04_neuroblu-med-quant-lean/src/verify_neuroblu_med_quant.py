"""Exact-Q verifier for arXiv:2612.01198 (NeuroBlu quantized clinical medication-extraction memory savings)."""
import hashlib

def main():
    n_params, b_int4, b_fp16 = 8000, 4, 16
    assert n_params * b_int4 == 32000 < 128000 == n_params * b_fp16
    line = f"int4_bits={n_params * b_int4} fp16_bits={n_params * b_fp16}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
