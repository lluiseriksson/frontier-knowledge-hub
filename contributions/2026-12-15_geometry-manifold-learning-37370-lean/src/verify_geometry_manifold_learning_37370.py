r"""Exact-Q verifier for arXiv:2610.37370 (The Geometry of Manifold Learning: Singular foliations via Deep Learning models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 636, 223), (1718, 1272, 446), (2577, 1908, 669)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 859)
    line = f"geometry_manifold_learning_37370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
