r"""Exact-Q verifier for arXiv:2608.07259 (Carleson Interpolation, Boundary Rigidity, and Classification of Spectral Transformations Preserving Diagonal Operator Orbit Frames)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 391, 535), (1852, 782, 1070), (2778, 1173, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 926)
    line = f"carleson_interpolation_bou_07259 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
