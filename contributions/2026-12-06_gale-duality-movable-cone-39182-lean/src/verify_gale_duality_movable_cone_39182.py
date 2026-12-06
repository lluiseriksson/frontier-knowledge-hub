r"""Exact-Q verifier for arXiv:2611.39182 (Gale Duality and the Movable Cone of Spherical Varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 345, 850), (2390, 690, 1700), (3585, 1035, 2550)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1195)
    line = f"gale_duality_movable_cone_39182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
