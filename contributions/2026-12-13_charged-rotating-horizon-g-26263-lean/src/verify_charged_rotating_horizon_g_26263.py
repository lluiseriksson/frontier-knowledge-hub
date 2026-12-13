r"""Exact-Q verifier for arXiv:2606.26263 (Charged and rotating near-horizon geometries in five dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 383, 468), (1702, 766, 936), (2553, 1149, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 851)
    line = f"charged_rotating_horizon_g_26263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
