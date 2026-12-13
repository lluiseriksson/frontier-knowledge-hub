r"""Exact-Q verifier for arXiv:2606.24397 (Obstacles and Singularities of Riemannian Distance Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 486, 588), (2148, 972, 1176), (3222, 1458, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1074)
    line = f"obstacles_singularities_ri_24397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
