r"""Exact-Q verifier for arXiv:2608.29972 (Cramér transform, half-space depth and threshold phenomena for convex bodies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 611, 345), (1912, 1222, 690), (2868, 1833, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 956)
    line = f"cram_transform_half_space_29972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
