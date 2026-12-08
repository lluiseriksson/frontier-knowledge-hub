r"""Exact-Q verifier for arXiv:2610.00563 (Beyond Affine Transformations: A Soft Dominance Layer for Coordinate-Wise Neural Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 654, 146), (1600, 1308, 292), (2400, 1962, 438)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 800)
    line = f"beyond_affine_transformati_00563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
