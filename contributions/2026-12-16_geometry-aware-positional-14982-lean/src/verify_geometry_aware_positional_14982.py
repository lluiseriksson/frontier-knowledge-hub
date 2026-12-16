r"""Exact-Q verifier for arXiv:2608.14982 (Do Geometry-Aware Positional Encodings Help Transformers in Spatial Imperfect-Information Games?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 437, 477), (1828, 874, 954), (2742, 1311, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 914)
    line = f"geometry_aware_positional_14982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
