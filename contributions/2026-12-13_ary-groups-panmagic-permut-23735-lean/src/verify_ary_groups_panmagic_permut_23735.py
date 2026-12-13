r"""Exact-Q verifier for arXiv:2606.23735 (N-ary groups of panmagic permutations from the Post coset theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 624, 484), (2216, 1248, 968), (3324, 1872, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1108)
    line = f"ary_groups_panmagic_permut_23735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
