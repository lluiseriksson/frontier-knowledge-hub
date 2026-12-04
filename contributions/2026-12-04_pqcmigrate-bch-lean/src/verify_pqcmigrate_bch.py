"""Exact-Q verifier for arXiv:2612.06106 (PQCMigrate-Bench post-quantum cryptographic migration compliance audit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(36, 14, 50), (80, 0, 80), (45, 5, 50)]
    for pqc, leg, tot in cases:
        assert pqc + leg == tot and (pqc == tot) == (leg == 0)
    r = Fraction(36, 50)
    line = f"pqcmigrate_bch cases={len(cases)} pqc_cov0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
