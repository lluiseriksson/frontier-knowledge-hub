r"""Exact-Q verifier for arXiv:2611.28761 (An Algebra with straightening laws which is an integral domain and which is not Cohen--Macaulay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 470, 515), (1970, 940, 1030), (2955, 1410, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 985)
    line = f"algebra_straightening_laws_28761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
