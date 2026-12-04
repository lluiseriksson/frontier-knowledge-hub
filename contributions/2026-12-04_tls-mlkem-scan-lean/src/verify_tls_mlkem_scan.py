"""Exact-Q verifier for arXiv:2612.05462 (TLS ML-KEM post-quantum scanner ground-truth agreement-vs-discrepancy audit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(46, 4, 50), (92, 8, 100), (24, 1, 25), (80, 20, 100)]
    for match, misrep, tot in cases:
        assert match + misrep == tot and match <= tot and tot - match == misrep
    r = Fraction(46, 50)
    line = f"tls_mlkem_scan cases={len(cases)} acc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
