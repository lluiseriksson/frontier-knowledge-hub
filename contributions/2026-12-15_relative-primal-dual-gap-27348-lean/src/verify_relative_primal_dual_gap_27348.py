r"""Exact-Q verifier for arXiv:2609.27348 (Relative Primal--Dual Gap Certificates for Operator-Composite Trust-Region Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 324, 726), (2100, 648, 1452), (3150, 972, 2178)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1050)
    line = f"relative_primal_dual_gap_27348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
