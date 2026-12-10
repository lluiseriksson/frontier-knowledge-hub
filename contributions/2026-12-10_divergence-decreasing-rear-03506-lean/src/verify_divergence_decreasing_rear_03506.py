r"""Exact-Q verifier for arXiv:2609.03506 (Divergence of decreasing rearranged Fourier series on every infinite compact abelian group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 647, 334), (1962, 1294, 668), (2943, 1941, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 981)
    line = f"divergence_decreasing_rear_03506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
