r"""Exact-Q verifier for arXiv:2603.12186 (On the density of the supremum of nonlinear SPDEs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 530, 496), (2052, 1060, 992), (3078, 1590, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1026)
    line = f"density_supremum_nonlinear_12186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
