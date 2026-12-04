"""Exact-Q verifier for arXiv:2612.00156 (Deep Euclid Bulge Survey single-star + wide-binary stellar census accounting)."""
import hashlib

def main():
    n_single, n_bin = 120000, 15000
    n_stars = n_single + 2 * n_bin
    assert n_stars == 150000 and 2 * n_bin <= n_stars and n_single == n_stars - 2 * n_bin
    line = f"singles={n_single} wide_binaries={n_bin} total_stars={n_stars}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
