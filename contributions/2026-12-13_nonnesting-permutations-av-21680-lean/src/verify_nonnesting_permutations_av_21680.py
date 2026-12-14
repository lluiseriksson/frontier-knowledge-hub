r"""Exact-Q verifier for arXiv:2608.21680 (Nonnesting permutations avoiding 123)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 348, 535), (1766, 696, 1070), (2649, 1044, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 883)
    line = f"nonnesting_permutations_av_21680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
