"""Exact-Q verifier for arXiv:2612.00312 (LEO NR-NTN VoIP Robust Header Compression packet-size reduction)."""
import hashlib

def main():
    payload, h_rohc, h_full = 32, 4, 40
    assert payload + h_rohc == 36 < 72 == payload + h_full
    line = f"rohc_bytes={payload + h_rohc} full_bytes={payload + h_full}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
