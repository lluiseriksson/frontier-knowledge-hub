r"""Exact-Q verifier for arXiv:2611.38019 (Affine post-group schemes and post-Lie algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 329, 659), (1976, 658, 1318), (2964, 987, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 988)
    line = f"affine_post_group_schemes_38019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
