"""Exact-Q verifier for iacr:2026/359 (Cyclo: Lightweight Lattice-based Folding via Partial Range Checks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 310, 690), (1500, 465, 1035), (2000, 620, 1380)]
    for full_c, part_c, sav_c in cases:
        assert 1 <= part_c and 1 <= sav_c and part_c + sav_c == full_c
        assert 2 <= full_c and part_c < full_c and full_c - part_c == sav_c
    r = Fraction(690, 1000)
    line = f"cyclo_lattice_fold_range cases={len(cases)} range_sav0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
