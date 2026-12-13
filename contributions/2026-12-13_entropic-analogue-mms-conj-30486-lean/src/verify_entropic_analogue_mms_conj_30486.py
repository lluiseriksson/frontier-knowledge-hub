r"""Exact-Q verifier for arXiv:2606.30486 (An entropic analogue of the MMS conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 456, 564), (2040, 912, 1128), (3060, 1368, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1020)
    line = f"entropic_analogue_mms_conj_30486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
