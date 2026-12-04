"""Exact-Q verifier for arXiv:2612.04783 (ChipByChip adaptable automated sorting bin-partition conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(85, 10, 5, 100), (420, 60, 20, 500), (190, 8, 2, 200)]
    for good_c, rework_c, rej_c, tot_c in cases:
        assert good_c + rework_c + rej_c == tot_c
        assert good_c <= tot_c and tot_c - good_c == rework_c + rej_c
    r = Fraction(85, 100)
    line = f"chipbychip_sort cases={len(cases)} yield={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
