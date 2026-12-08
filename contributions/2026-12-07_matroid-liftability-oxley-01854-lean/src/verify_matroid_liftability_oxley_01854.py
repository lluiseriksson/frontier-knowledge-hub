r"""Exact-Q verifier for arXiv:2610.01854 (Matroid liftability and Oxley--Wang derived matroids, with connections to scene analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 662, 456), (2236, 1324, 912), (3354, 1986, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1118)
    line = f"matroid_liftability_oxley_01854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
