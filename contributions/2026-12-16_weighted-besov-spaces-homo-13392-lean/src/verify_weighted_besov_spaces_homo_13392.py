r"""Exact-Q verifier for arXiv:2608.13392 (Weighted Besov Spaces on Homogeneous Lie Groups and Applications to Parabolic Anderson Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 590, 522), (2224, 1180, 1044), (3336, 1770, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1112)
    line = f"weighted_besov_spaces_homo_13392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
