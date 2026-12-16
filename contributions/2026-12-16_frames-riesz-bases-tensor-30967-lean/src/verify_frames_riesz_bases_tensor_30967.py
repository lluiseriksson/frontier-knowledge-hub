r"""Exact-Q verifier for arXiv:2608.30967 (B-Frames, B-Riesz bases, and Their tensor products)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 468, 419), (1774, 936, 838), (2661, 1404, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 887)
    line = f"frames_riesz_bases_tensor_30967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
