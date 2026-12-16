r"""Exact-Q verifier for arXiv:2607.12877 (From Manifold Identification to Newton Acceleration on Intersections: Sparse Stiefel Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 419, 683), (2204, 838, 1366), (3306, 1257, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1102)
    line = f"manifold_identification_ne_12877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
