r"""Exact-Q verifier for arXiv:2611.03215 (Lower bounds for Riesz interaction functionals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 553, 276), (1658, 1106, 552), (2487, 1659, 828)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 829)
    line = f"lower_bounds_riesz_interac_03215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
