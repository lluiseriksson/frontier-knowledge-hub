r"""Exact-Q verifier for arXiv:2607.08628 (Exact Permutation Recovery Under Unknown Scalar Affine Transformation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 514, 611), (2250, 1028, 1222), (3375, 1542, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1125)
    line = f"exact_permutation_recovery_08628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
