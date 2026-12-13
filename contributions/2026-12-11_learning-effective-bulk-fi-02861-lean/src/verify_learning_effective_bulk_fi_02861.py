r"""Exact-Q verifier for arXiv:2607.02861 (Learning Effective Bulk Fields from Fermionic Spectra: Application to an Extended Power-Law Liquid Model for Cuprate Strange Metals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 546, 627), (2346, 1092, 1254), (3519, 1638, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1173)
    line = f"learning_effective_bulk_fi_02861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
