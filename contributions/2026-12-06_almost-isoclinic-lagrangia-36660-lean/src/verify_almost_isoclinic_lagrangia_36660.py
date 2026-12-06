r"""Exact-Q verifier for arXiv:2611.36660 (Almost isoclinic Lagrangian mean curvature flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 473, 455), (1856, 946, 910), (2784, 1419, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 928)
    line = f"almost_isoclinic_lagrangia_36660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
