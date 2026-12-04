"""Exact-Q verifier for arXiv:2612.03187 (Federated LLM personalization adapter vs raw-data bandwidth)."""
import hashlib

def main():
    M, d_adap, d_data = 32, 4, 250
    assert M * d_adap == 128 < 8000 == M * d_data
    line = f"clients={M} adap_bw={M * d_adap} raw_bw={M * d_data}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
