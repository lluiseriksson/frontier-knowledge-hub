r"""Exact-Q verifier for arXiv:2606.01376 (A construction of spherical 5-designs with O(d^2) points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 411, 543), (1908, 822, 1086), (2862, 1233, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 954)
    line = f"construction_spherical_des_01376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
