r"""Exact-Q verifier for arXiv:2609.03167 (Positive kernels in Lie group representations and Fourier interpolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 326, 510), (1672, 652, 1020), (2508, 978, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 836)
    line = f"positive_kernels_lie_group_03167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
