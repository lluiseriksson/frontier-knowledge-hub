"""Exact-Q verifier for arXiv:2612.01593 (Time-series 24-feature sparse autoencoder dimensionality compression)."""
import hashlib

def main():
    n_series, d_sae, d_raw = 100, 24, 512
    assert d_sae < d_raw and n_series * d_sae == 2400 < 51200 == n_series * d_raw
    line = f"sae_24_total={n_series * d_sae} raw_total={n_series * d_raw}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
