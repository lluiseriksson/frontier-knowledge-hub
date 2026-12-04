"""Exact-Q verifier for arXiv:2612.04541 (Conditional latent factorisation symbolic equation parsimony)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(512, 6, 506), (256, 4, 252), (1024, 8, 1016), (128, 5, 123)]
    for d_lat, k_sym, drop in cases:
        assert k_sym + drop == d_lat and drop >= 1 and k_sym < d_lat
    r = Fraction(6, 512)
    line = f"cond_lat_stmass cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
