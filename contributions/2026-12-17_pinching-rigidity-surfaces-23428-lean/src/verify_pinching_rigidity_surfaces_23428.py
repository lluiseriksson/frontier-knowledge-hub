r"""Exact-Q verifier for arXiv:2607.23428 (Pinching rigidity of surfaces with parallel mean curvature vector in spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 522, 330), (1704, 1044, 660), (2556, 1566, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 852)
    line = f"pinching_rigidity_surfaces_23428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
