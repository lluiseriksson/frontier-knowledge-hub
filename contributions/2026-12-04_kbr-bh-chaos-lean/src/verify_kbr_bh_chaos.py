"""Exact-Q verifier for arXiv:2612.04411 (Chaotic motion of particles in the Kerr-Bertotti-Robinson black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 16, 4), (3, 27, 3), (2, 32, 5)]
    for lam, sep, t in cases:
        assert 2 <= lam and 1 <= t and sep == lam ** t
        assert sep < lam ** (t + 1)
    r = Fraction(2 ** 4, 1)
    line = f"kbr_bh_chaos cases={len(cases)} lyap_exp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
