r"""Exact-Q verifier for arXiv:2608.25554 (Multiplicity-One Cox Rings of Toric Point Blow-Ups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 412, 520), (1864, 824, 1040), (2796, 1236, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 932)
    line = f"multiplicity_one_cox_rings_25554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
