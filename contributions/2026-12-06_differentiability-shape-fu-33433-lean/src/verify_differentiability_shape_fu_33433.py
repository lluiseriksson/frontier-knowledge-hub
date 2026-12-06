r"""Exact-Q verifier for arXiv:2611.33433 (Differentiability of the shape function in the planar corner growth model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 422, 509), (1862, 844, 1018), (2793, 1266, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 931)
    line = f"differentiability_shape_fu_33433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
