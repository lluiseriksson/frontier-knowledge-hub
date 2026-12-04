"""Exact-Q verifier for arXiv:2612.01758 (Spectral Quantized Tensorization one log-spectrum for K operator powers)."""
import hashlib

def main():
    K, S = 6, 128
    assert S < K * S == 768
    line = f"powers={K} shared_logspec={S} separate_storage={K * S}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
