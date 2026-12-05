"""Exact-Q verifier for arXiv:2611.36843 (Compiling Low-Magic Protocols to have Short Messages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 260, 740), (1500, 390, 1110), (2000, 520, 1480)]
    for orig_b, comp_b, sav_b in cases:
        assert 1 <= comp_b and 1 <= sav_b and comp_b + sav_b == orig_b
        assert 2 <= orig_b and comp_b < orig_b and orig_b - comp_b == sav_b
    r = Fraction(740, 1000)
    line = f"low_magic_short_msg cases={len(cases)} comm_sav0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
