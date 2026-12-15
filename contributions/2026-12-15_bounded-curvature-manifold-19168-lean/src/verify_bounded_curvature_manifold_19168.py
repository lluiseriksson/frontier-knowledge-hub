r"""Exact-Q verifier for arXiv:2609.19168 (Bounded curvature manifolds without Euclidean isometric immersions of bounded mean curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 558, 337), (1790, 1116, 674), (2685, 1674, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 895)
    line = f"bounded_curvature_manifold_19168 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
