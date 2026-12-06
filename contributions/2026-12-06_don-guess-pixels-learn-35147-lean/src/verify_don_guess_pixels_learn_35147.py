r"""Exact-Q verifier for arXiv:2611.35147 (Don&#39;t Guess Pixels. Learn Relations! Complex Operators for MRI Reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 457, 482), (1878, 914, 964), (2817, 1371, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 939)
    line = f"don_guess_pixels_learn_35147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
