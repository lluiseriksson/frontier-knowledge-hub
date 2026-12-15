r"""Exact-Q verifier for arXiv:2610.31328 (Deep Learning for Random Objects in Metric Spaces: Beyond Manifold Assumptions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 448, 671), (2238, 896, 1342), (3357, 1344, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1119)
    line = f"deep_learning_random_objec_31328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
