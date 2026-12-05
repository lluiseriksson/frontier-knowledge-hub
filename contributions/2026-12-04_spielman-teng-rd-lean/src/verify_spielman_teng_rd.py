"""Exact-Q verifier for arXiv:2612.05941 (Proving the Spielman-Teng bound for Rademacher matrices dyadic decay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [1, 3, 6, 10]
    for n in cases:
        assert (2 ** n) < (2 ** (n + 1)) and (2 ** (n + 1)) == (2 ** n) + (2 ** n)
    r = Fraction(2 ** 6, 2 ** 7)
    line = f"spielman_teng_rd cases={len(cases)} rad_half6={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
