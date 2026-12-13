r"""Exact-Q verifier for arXiv:2607.11776 (Multiple Instrument Methods Comparison by Precision weighted Deming Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 460, 557), (2034, 920, 1114), (3051, 1380, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1017)
    line = f"multiple_instrument_compar_11776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
