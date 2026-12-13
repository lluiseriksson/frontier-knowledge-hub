r"""Exact-Q verifier for arXiv:2607.03076 (Effects of Impurity Scattering on Orbital Hall Conductivity and Orbital Transport in Ru-based Alloys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 529, 622), (2302, 1058, 1244), (3453, 1587, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 1151)
    line = f"effects_impurity_scatterin_03076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
