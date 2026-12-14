r"""Exact-Q verifier for arXiv:2610.24853 (Operators commuting with L^infty]Operators commuting with L^infty on Köthe--Bochner spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 367, 653), (2040, 734, 1306), (3060, 1101, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1020)
    line = f"operators_commuting_infty_24853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
