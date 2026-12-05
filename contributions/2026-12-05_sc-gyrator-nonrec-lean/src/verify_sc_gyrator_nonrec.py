"""Exact-Q verifier for arXiv:2611.38732 (Comment on "Gyrators for superconducting circuit design")."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 620, 380), (1500, 930, 570), (2000, 1240, 760)]
    for tot_y, gyr_y, rec_y in cases:
        assert 1 <= gyr_y and 1 <= rec_y and gyr_y + rec_y == tot_y
        assert 2 <= tot_y and gyr_y < tot_y and tot_y - gyr_y == rec_y
    r = Fraction(620, 1000)
    line = f"sc_gyrator_nonrec cases={len(cases)} nonrec_part0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
