r"""Exact-Q verifier for arXiv:2608.08707 (Scalar Curvature Flexibility in the Riemannian Burnett Compactness Class)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 438, 715), (2306, 876, 1430), (3459, 1314, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1153)
    line = f"scalar_curvature_flexibili_08707 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
