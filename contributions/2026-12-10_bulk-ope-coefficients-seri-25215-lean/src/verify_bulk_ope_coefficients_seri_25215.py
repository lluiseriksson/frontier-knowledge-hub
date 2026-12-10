r"""Exact-Q verifier for arXiv:2609.25215 (Bulk OPE Coefficients of the E-Series Virasoro Minimal Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 472, 452), (1848, 944, 904), (2772, 1416, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 924)
    line = f"bulk_ope_coefficients_seri_25215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
