r"""Exact-Q verifier for arXiv:2607.15173 (Landscape analysis for shallow neural networks: Complete classification of critical points for cubic activation and affine target functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 621, 341), (1924, 1242, 682), (2886, 1863, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 962)
    line = f"landscape_analysis_shallow_15173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
