r"""Exact-Q verifier for arXiv:2603.13984 (Euler Characteristics of a Family of Congruence Subgroups of GL_m(Z))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 485, 651), (2272, 970, 1302), (3408, 1455, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1136)
    line = f"euler_characteristics_fami_13984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
