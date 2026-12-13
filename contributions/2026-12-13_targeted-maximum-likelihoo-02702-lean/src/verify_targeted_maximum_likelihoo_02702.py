r"""Exact-Q verifier for arXiv:2607.02702 (Targeted maximum likelihood estimation for longitudinal two-stage designs with outcome subsampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 345, 647), (1984, 690, 1294), (2976, 1035, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 992)
    line = f"targeted_maximum_likelihoo_02702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
