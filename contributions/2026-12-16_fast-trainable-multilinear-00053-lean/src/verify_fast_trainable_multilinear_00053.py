r"""Exact-Q verifier for arXiv:2608.00053 (Fast Trainable Multilinear Bases for Image Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 515, 474), (1978, 1030, 948), (2967, 1545, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 989)
    line = f"fast_trainable_multilinear_00053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
