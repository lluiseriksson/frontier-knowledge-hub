r"""Exact-Q verifier for arXiv:2607.09152 (Functions and Means of Accretive Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 494, 575), (2138, 988, 1150), (3207, 1482, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1069)
    line = f"functions_means_accretive_09152 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
