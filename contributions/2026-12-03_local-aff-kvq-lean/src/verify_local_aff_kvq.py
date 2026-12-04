"""Exact-Q verifier for arXiv:2612.03029 (Local Affine KV-Cache Quantization persistent channel offset cancellation)."""
import hashlib

def main():
    q, k1, k2, c = 7, 13, 5, 19
    diff_raw = q * (k1 + c) - q * (k2 + c)
    diff_centered = q * (k1 - k2)
    assert diff_raw == diff_centered == 56
    line = f"q={q} k=({k1},{k2}) offset={c} raw_diff={diff_raw} centered_diff={diff_centered}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
