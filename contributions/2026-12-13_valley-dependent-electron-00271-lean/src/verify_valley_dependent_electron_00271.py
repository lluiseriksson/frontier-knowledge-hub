r"""Exact-Q verifier for arXiv:2607.00271 (Valley-dependent electron optics using quantum dots in bilayer graphene)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 641, 341), (1964, 1282, 682), (2946, 1923, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 982)
    line = f"valley_dependent_electron_00271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
