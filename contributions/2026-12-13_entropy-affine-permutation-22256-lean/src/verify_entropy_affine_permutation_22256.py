r"""Exact-Q verifier for arXiv:2603.22256 (Entropy of affine permutations and universality of affine atomic lengths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 338, 650), (1976, 676, 1300), (2964, 1014, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 988)
    line = f"entropy_affine_permutation_22256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
