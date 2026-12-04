"""Exact-Q verifier for arXiv:2612.04096 (500-stock to 23-factor correlation matrix compression)."""
import hashlib
from fractions import Fraction

def main():
    n_stocks, k_factors = 500, 23
    full_pairs = n_stocks * (n_stocks - 1) // 2
    fac_pairs = k_factors * (k_factors - 1) // 2
    assert full_pairs == 124750 and fac_pairs == 253 and fac_pairs < full_pairs
    ratio = Fraction(full_pairs, fac_pairs)
    line = f"full_pairs={full_pairs} fac_pairs={fac_pairs} compression={ratio}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
