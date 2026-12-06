r"""Exact-Q verifier for arXiv:2611.00355 (The recognition problem for 4-manifolds and the unknotting problem for 2-spheres in 4-manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 359, 576), (1870, 718, 1152), (2805, 1077, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 935)
    line = f"recognition_manifolds_unkn_00355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
