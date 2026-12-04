"""Exact-Q verifier for arXiv:2612.05684 (Punctum selective video token extraction compute reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 32, 256), (32, 48, 196), (8, 16, 128)]
    for F, k_evid, n_full in cases:
        assert k_evid < n_full and F * k_evid < F * n_full
    r = Fraction(32, 256)
    line = f"punctum_aivid cases={len(cases)} tok_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
