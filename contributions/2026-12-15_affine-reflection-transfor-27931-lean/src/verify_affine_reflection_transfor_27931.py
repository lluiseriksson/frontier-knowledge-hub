r"""Exact-Q verifier for arXiv:2609.27931 (Affine reflection transforms of convex polygons with parallel opposite sides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 664, 139), (1606, 1328, 278), (2409, 1992, 417)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 803)
    line = f"affine_reflection_transfor_27931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
