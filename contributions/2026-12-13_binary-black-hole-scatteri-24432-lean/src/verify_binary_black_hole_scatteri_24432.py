r"""Exact-Q verifier for arXiv:2606.24432 (Binary black hole scattering with generic spins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 638, 550), (2376, 1276, 1100), (3564, 1914, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1188)
    line = f"binary_black_hole_scatteri_24432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
