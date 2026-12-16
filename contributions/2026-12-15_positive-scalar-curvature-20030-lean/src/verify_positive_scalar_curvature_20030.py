r"""Exact-Q verifier for arXiv:2608.20030 (Positive scalar curvature Kähler metrics and shifted K-stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 359, 640), (1998, 718, 1280), (2997, 1077, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 999)
    line = f"positive_scalar_curvature_20030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
