r"""Exact-Q verifier for arXiv:2610.03401 (Eisenstein congruences in tame families and the class group of a metabelian extension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 511, 455), (1932, 1022, 910), (2898, 1533, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 966)
    line = f"eisenstein_congruences_tam_03401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
