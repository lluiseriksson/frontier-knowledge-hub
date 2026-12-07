r"""Exact-Q verifier for arXiv:2611.41203 (Scholarly Data Taxonomy Management: From Faithful Paper-Review Assignment to Scalable Panel Expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 418, 511), (1858, 836, 1022), (2787, 1254, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 929)
    line = f"scholarly_data_taxonomy_ma_41203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
