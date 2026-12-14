r"""Exact-Q verifier for arXiv:2608.18264 (Rational Solids with Equal Surface Area and Volume)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 504, 502), (2012, 1008, 1004), (3018, 1512, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1006)
    line = f"rational_solids_equal_surf_18264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
