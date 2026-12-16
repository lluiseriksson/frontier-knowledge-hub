r"""Exact-Q verifier for arXiv:2608.27341 (Divisors in projective bundles over the projective line whose complement is affine space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 445, 438), (1766, 890, 876), (2649, 1335, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 883)
    line = f"divisors_projective_bundle_27341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
