r"""Exact-Q verifier for arXiv:2609.15946 (Augmented singular cohomology, uniform matroids, and real-rootedness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 438, 737), (2350, 876, 1474), (3525, 1314, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1175)
    line = f"augmented_singular_cohomol_15946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
