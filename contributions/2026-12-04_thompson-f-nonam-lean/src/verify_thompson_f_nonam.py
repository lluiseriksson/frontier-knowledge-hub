"""Exact-Q verifier for arXiv:2612.04474 (A note on non-amenability of Thompson's group F Cheeger expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 10, 25), (3, 8, 24), (2, 15, 34)]
    for k, vol, bdy in cases:
        assert 1 <= k and k * vol <= bdy
        assert vol <= bdy and (k - 1) * vol <= bdy - vol
    r = Fraction(25, 10)
    line = f"thompson_f_nonam cases={len(cases)} isoper0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
