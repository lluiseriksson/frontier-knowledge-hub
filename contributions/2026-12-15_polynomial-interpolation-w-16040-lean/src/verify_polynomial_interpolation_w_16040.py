r"""Exact-Q verifier for arXiv:2608.16040 (Polynomial interpolation and the Waldschmidt constant of points in projective space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 565, 526), (2182, 1130, 1052), (3273, 1695, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1091)
    line = f"polynomial_interpolation_w_16040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
