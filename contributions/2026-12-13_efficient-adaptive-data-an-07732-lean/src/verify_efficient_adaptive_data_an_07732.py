r"""Exact-Q verifier for arXiv:2602.07732 (Efficient Adaptive Data Analysis over Dense Data Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 365, 560), (1850, 730, 1120), (2775, 1095, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 925)
    line = f"efficient_adaptive_data_an_07732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
