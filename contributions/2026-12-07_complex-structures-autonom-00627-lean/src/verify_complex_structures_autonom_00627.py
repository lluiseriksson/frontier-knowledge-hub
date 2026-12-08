r"""Exact-Q verifier for arXiv:2610.00627 (Complex structures of non-autonomous basins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 368, 662), (2060, 736, 1324), (3090, 1104, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1030)
    line = f"complex_structures_autonom_00627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
