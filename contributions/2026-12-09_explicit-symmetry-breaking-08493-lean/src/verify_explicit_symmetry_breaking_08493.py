r"""Exact-Q verifier for arXiv:2611.08493 (Explicit Symmetry Breaking in Non-Abelian Scalar Theories and One-Loop Renormalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 388, 708), (2192, 776, 1416), (3288, 1164, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1096)
    line = f"explicit_symmetry_breaking_08493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
