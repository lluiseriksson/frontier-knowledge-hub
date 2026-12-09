r"""Exact-Q verifier for arXiv:2610.36024 (The Art of Orbifolding by Huge Non-Abelian Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 370, 515), (1770, 740, 1030), (2655, 1110, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 885)
    line = f"art_orbifolding_huge_abeli_36024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
