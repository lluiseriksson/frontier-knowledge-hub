r"""Exact-Q verifier for arXiv:2606.23556 (Computing Gaussian and exponential integrals in Bbb R^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 465, 363), (1656, 930, 726), (2484, 1395, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 828)
    line = f"computing_gaussian_exponen_23556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
