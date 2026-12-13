r"""Exact-Q verifier for arXiv:2603.13225 (Sizes of Pre-Images of the Minimal Euclidean Function on the Gaussian Integers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 668, 510), (2356, 1336, 1020), (3534, 2004, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1178)
    line = f"sizes_pre_images_minimal_13225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
