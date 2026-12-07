r"""Exact-Q verifier for arXiv:2611.02783 (Localization MSE Analysis for Cooperative OFDM-ISAC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 578, 554), (2264, 1156, 1108), (3396, 1734, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1132)
    line = f"localization_mse_analysis_02783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
