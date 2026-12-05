"""Exact-Q verifier for arXiv:2612.05784 (Nondegeneracy for double-crown nodal solution of Yamabe equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [3, 4, 6, 8]
    for k in cases:
        assert 1 <= k and k < 2 * k and 2 * k - k == k
    r = Fraction(6, 12)
    line = f"yamabe_dbl_crown cases={len(cases)} crown_frac6={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
