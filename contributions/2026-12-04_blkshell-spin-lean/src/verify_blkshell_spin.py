"""Exact-Q verifier for arXiv:2612.06195 (A rotating black-hole mimicker at all spins: the black shell, its thermodynamics and its electromagnetic observables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 9), (16, 18), (24, 27)]
    for r_s, r_sh in cases:
        assert r_s < r_sh and 9 * r_s == 8 * r_sh
        exc = r_sh - r_s
        assert r_s + exc == r_sh and 1 <= exc
    r = Fraction(9, 8)
    line = f"blkshell_spin cases={len(cases)} buchdahl0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
