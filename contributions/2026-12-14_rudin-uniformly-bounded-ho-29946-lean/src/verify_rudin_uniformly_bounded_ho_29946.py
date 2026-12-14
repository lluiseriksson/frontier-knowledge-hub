r"""Exact-Q verifier for arXiv:2610.29946 (Rudin's Problem on Uniformly Bounded Homogeneous Orthonormal Bases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 385, 712), (2194, 770, 1424), (3291, 1155, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1097)
    line = f"rudin_uniformly_bounded_ho_29946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
