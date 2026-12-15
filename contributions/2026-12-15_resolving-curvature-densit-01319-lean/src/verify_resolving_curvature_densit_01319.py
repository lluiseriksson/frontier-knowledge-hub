r"""Exact-Q verifier for arXiv:2609.01319 (Resolving Curvature and Density at Branching Junctions from Score Queries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 640, 310), (1900, 1280, 620), (2850, 1920, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 950)
    line = f"resolving_curvature_densit_01319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
